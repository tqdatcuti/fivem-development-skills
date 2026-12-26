---
name: ui-nui-development
description: NUI/CEF: SendNUIMessage, RegisterNUICallback, focus, fetch POST, validate input từ trình duyệt. Đọc khi làm giao diện web trong game.
---
# UI / NUI Development

## Mục đích

Giao diện web chạy trong game trao đổi đúng với Lua: mở/đóng có kiểm soát focus, JS gọi lại Lua được, và mọi dữ liệu từ trình duyệt đều bị coi là không đáng tin.

## Kích hoạt

fxmanifest có `ui_page` và `files {}`; code có `SendNUIMessage` / `RegisterNUICallback` / `SetNuiFocus`; thư mục `web/` (hoặc `html/`) chứa HTML/CSS/JS.

## Kiến thức & quy tắc

- Khai trong fxmanifest: `ui_page 'web/index.html'` và `files { 'web/index.html', 'web/app.js', 'web/style.css' }` — thiếu mục nào trong `files` thì file đó không tải được trong game (dù chạy được trong trình duyệt thường).
- Lua → JS: `SendNUIMessage({ action = 'open', data = ... })`. JS lắng nghe `window.addEventListener('message', ...)` và rẽ nhánh theo `event.data.action`.
- JS → Lua: `fetch(`https://${GetParentResourceName()}/tênCallback`, { method: 'POST', headers: { 'Content-Type': 'application/json; charset=UTF-8' }, body: JSON.stringify({...}) })`. Phần resource name **bắt buộc** dùng `GetParentResourceName()`, không hardcode tên thư mục — cứng tên sẽ vỡ khi đổi tên resource.
- `RegisterNUICallback(name, function(data, cb) ... cb(result) end)` ở Lua: callback `cb` **phải luôn được gọi** ở mọi nhánh, thiếu là promise phía JS treo vĩnh viễn.
- Focus: mở UI gọi `SetNuiFocus(true, false)`; cần con trỏ chuột trong lúc mở thì tham số thứ hai `true`. Đóng UI luôn gọi `SetNuiFocus(false, false)`. Khi mở UI có focus, phím game bị chặn — xử lý phím đóng cửa (Escape) ở JS bằng `keydown` rồi fetch callback đóng, không dùng vòng `IsControlJustPressed` ở Lua.
- Vòng đời focus: đóng focus ở mọi đường — đóng UI thường, huỷ dialog, và `onResourceStop` lọc đúng resource của mình. Focus kẹt khiến người chơi không điều khiển nhân vật được.
- **Client/NUI không đáng tin**: người chơi sửa được file JS, gõ fetch bằng console. Lua client validate kiểu/khoảng mọi field nhận từ NUI, và server validate lại lần nữa trước khi trừ tiền/cộng đồ — NUI chỉ là trải nghiệm, không phải bảo mật.
- URL fetch phải đúng dạng `https://<resource>/<callbackName>`; sai tên resource/callback → lỗi 404 trong DevTools của FiveM (F8 → NUI DevTools) chứ không báo đỏ ở Lua.

## API

`SendNUIMessage`, `RegisterNUICallback`, `SetNuiFocus(hasFocus, hasCursor)`, `SetNuiFocusKeepInput` (tuỳ trường hợp mở UI vừa tương tác vừa di chuyển — kiểm tra nhu cầu), `GetParentResourceName()` phía JS, `fetch` POST JSON.

## Ví dụ

```lua
-- client.lua
RegisterNUICallback('closeShop', function(_, cb)
    cb('ok')
    SetNuiFocus(false, false)
    SendNUIMessage({ action = 'close' })
end)

RegisterNUICallback('buyItem', function(data, cb)
    local amount = data and data.amount
    if type(amount) ~= 'number' then
        cb({ ok = false, error = 'invalid_amount' })
        return
    end
    -- Lua 5.4 chuẩn không có math.clamp (chỉ có khi ox_lib nạp module math);
    -- clamp bằng min/max cho không phụ thuộc thư viện:
    amount = math.max(1, math.min(20, math.floor(amount)))

    -- chỉ forward yêu cầu đã validate sơ bộ; server kiểm tra lại tiền/số lượng mới trừ
    TriggerServerEvent('myres:server:buyItem', amount)
    cb({ ok = true })
end)

local function openShop()
    SetNuiFocus(true, true)
    SendNUIMessage({ action = 'open', items = { { name = 'water', price = 50 } } })
end

AddEventHandler('onResourceStop', function(res)
    if res ~= GetCurrentResourceName() then return end
    SetNuiFocus(false, false)
end)
```

```js
// web/app.js
const resourceName = window.GetParentResourceName();

async function nuiFetch(name, data = {}) {
  const resp = await fetch(`https://${resourceName}/${name}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json; charset=UTF-8' },
    body: JSON.stringify(data),
  }).catch(() => null);
  return resp && resp.ok ? resp.json().catch(() => null) : null;
}

window.addEventListener('message', (event) => {
  const { action, items } = event.data || {};
  if (action === 'open') renderItems(items);
  if (action === 'close') document.body.style.display = 'none';
});

window.addEventListener('keydown', (event) => {
  if (event.key === 'Escape') nuiFetch('closeShop');
});
```

## Lỗi thường gặp

- `cb` không được gọi ở nhánh lỗi validate → JS chờ mãi, UI bị khoá tính năng đó.
- Mở focus nhưng quên đường đóng (đóng bằng nút X ở JS mà quên `SetNuiFocus(false,false)` phía Lua).
- Hardcode `https://myres/...` trong JS → vỡ khi đổi tên thư mục resource.
- Tin giá tiền/số lượng từ JS mà không validate ở Lua client + server.
- Thiếu file trong `files {}` → trắng trang trong game nhưng chạy ngon ở trình duyệt.

## Checklist

- [ ] `ui_page` + mọi file web có trong `files {}`  - [ ] JS dùng `GetParentResourceName()` cho mọi fetch
- [ ] Mọi nhánh `RegisterNUICallback` đều gọi `cb`  - [ ] Focus được thả khi đóng và khi resource stop
- [ ] Validate input NUI ở client và server

## Tham chiếu

[resource-development](../resource-development/SKILL.md) · [security-best-practices](../security-best-practices/SKILL.md) · https://docs.fivem.net/docs/scripting-manual/nui-development/
