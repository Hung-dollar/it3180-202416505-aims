# Lab 05 – Câu hỏi thảo luận

## Upstream-first và release-first

Upstream-first sửa lỗi trên nhánh phát triển chính trước, sau đó lan truyền
commit sửa lỗi sang các nhánh phát hành cần thiết. Cách này tránh sửa lặp lại,
nhưng mỗi dòng phát hành vẫn phải được cập nhật và kiểm toán.

Release-first tạo hotfix từ đúng baseline đã phát hành, phát hành bản vá trên
dòng đó, rồi lan truyền phần sửa mã sang master và các release khác. Cách này
đưa bản sửa nhanh tới người dùng nhưng cần tách commit sửa lỗi khỏi commit
nâng phiên bản để tránh kéo nhầm số phiên bản cũ sang dòng mới.

## Phát hiện quên lan truyền hotfix

`git cherry -v origin/master origin/release/lab04` cho biết thay đổi nào có
trên release nhưng chưa có bản tương đương trên master. Dấu `+` là chưa có;
dấu `-` là đã có thay đổi tương đương. Có thể dùng
`git log --all --grep="cherry picked from commit <FIX_SHA>"` để rà soát các
bản cherry-pick, sau đó chạy kiểm tra hành vi trên từng dòng phiên bản.
