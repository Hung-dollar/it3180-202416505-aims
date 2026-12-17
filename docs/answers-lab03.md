# Lab 03 – Câu hỏi thảo luận

## Merge base là gì?

Merge base là tổ tiên chung gần nhất của hai nhánh. Git dùng điểm này để xác
định phần thay đổi riêng trên từng nhánh khi merge hoặc tạo so sánh Pull
Request. Nếu chọn sai base cho PR, PR có thể chứa các commit không liên quan
hoặc bỏ sót thay đổi cần review.

## Vì sao master/release/* phải dùng revert?

Các nhánh này có lịch sử đã chia sẻ và là baseline cho nhóm hoặc bản phát hành.
`git reset` di chuyển con trỏ nhánh và viết lại lịch sử, có thể làm mất commit
đối với người khác. `git revert` tạo commit mới đảo ngược thay đổi, giữ nguyên
lịch sử và cho phép review qua Pull Request.

## Reset, reflog và revert

`reset --soft` giữ thay đổi ở staging; `reset --mixed` (mặc định) đưa thay đổi
về working directory; `reset --hard` xóa thay đổi chưa lưu. Reflog ghi lại
các vị trí HEAD gần đây và giúp tìm lại commit sau khi reset nhầm. Chỉ dùng
reset trên lịch sử chưa chia sẻ; dùng revert qua PR cho lịch sử chung.
