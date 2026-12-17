---
title: SimuSpel NL – blog vệ tinh game mô phỏng (đợt 1: nông trại)
date: 2026-12-17
status: approved
type: brainstorm
next: plan.md
---

## 1. Problem Statement
SpelletjesHiHi cần thêm một blog vệ tinh tiếng Hà Lan chuyên game mô phỏng (simulator) để bắt từ khóa thể loại và dẫn người đọc về spelletjeshihi.com. Đợt 1 gồm 3 bài về thể loại Farming Simulator – nông trại. Giao diện phải khác hẳn trang mẫu mainseru-id.pages.dev.

## 2. Requirements (Approved)
- Functional: trang chủ, trang danh sách bài, trang chuyên mục, 3 bài viết, sitemap.xml, robots.txt, 404. Mỗi game trong bài là game có thật, kèm URL nguồn cụ thể. Cuối mỗi bài có nút "Speel meer gratis spelletjes" dẫn về https://spelletjeshihi.com/.
- Non-functional: HTML tĩnh, không cookie/tracking, tải nhanh, chuẩn SEO (title, meta, canonical, JSON-LD Article), mobile-first.

## 3. Tech Stack (Approved)
Python 3 generator (1 file content + 1 file build) → HTML tĩnh trong public/. Host: Cloudflare Pages (simuspel-nl.pages.dev), nguồn: repo GitHub JollySnowTumble/simuspel-nl.

## 4. Evaluated Approaches
| Approach | Pros | Cons | Decision |
|---|---|---|---|
| A. Copy generator gamewijzer, đổi CSS | Nhanh, đã chạy ổn | Bố cục giống trang mẫu | Rejected |
| B. Generator mới, layout tạp chí sáng | Khác hẳn mẫu, dễ thêm bài | Viết lại template | **Selected** |
| C. Static site framework (Astro/Hugo) | Nhiều tính năng | Cần build tool trên Cloudflare, nặng | Rejected |
| D. Zip + upload tay lên Cloudflare | Không cần GitHub | Mỗi lần thêm bài phải upload | Rejected (user chọn GitHub) |

## 5. Final Architecture
content.py (bài, game, nguồn) → build.py → public/*.html → GitHub main → Cloudflare Pages (build: `python3 build.py`, output `public`).

## 6. Project Structure
simuspel-nl/ build.py · content.py · static/style.css · static/logo.svg · static/img/*.svg · public/ (sinh ra) · CLAUDE.md · README.md · docs/ · plans/

## 7. Implementation Phasing
| Phase | Deliverable |
|---|---|
| 1 | Generator + 1 bài + giao diện tạp chí, build local, kiểm tra HTML |
| 2 | Đủ 3 bài, trang chủ/chuyên mục/sitemap |
| 3 | GitHub repo + Cloudflare Pages live, kiểm tra trang thật |

## 8. Risks & Mitigations
| Rủi ro | Giảm thiểu |
|---|---|
| Tên simuspel-nl đã có chủ trên Cloudflare | Kiểm tra khi tạo project, dùng tên dự phòng simuspel-nl-1 / spelsimulator-nl |
| Chưa đăng nhập Cloudflare | User tự đăng nhập; Claude không nhập mật khẩu |
| Thông tin game sai/lỗi thời | Chỉ dùng dữ kiện đã kiểm chứng từ trang chính thức / store |
| Ảnh có bản quyền | Chỉ dùng hình minh hoạ SVG tự vẽ |

## 9. Success Criteria
- https://simuspel-nl.pages.dev/ trả 200, có 3 bài, mỗi bài ≥ 5 game, mỗi game ≥ 1 URL nguồn mở được.
- Mỗi bài có nút cuối bài trỏ đúng https://spelletjeshihi.com/.
- Link portal đối thủ (Poki) có rel="nofollow noopener".

## 10. Decisions Locked
1. Ngôn ngữ: tiếng Hà Lan. 2. Giao diện: tạp chí sáng, khác mẫu. 3. Đợt 1: 3 bài nông trại. 4. ~5 game/bài. 5. Deploy GitHub + Cloudflare Pages. 6. Không cookie, không tracking. 7. Ảnh: SVG tự vẽ. 8. Poki = nofollow; App Store/Steam/trang chính thức = link thường. 9. Nút cuối bài về spelletjeshihi.com. 10. Chuyên mục City Building và Restaurant để đợt sau.

## 11. Out of Scope
Bài City Building / Restaurant, tìm kiếm trên site, RSS, bình luận, analytics, tên miền riêng.

## 12. Next Step
User duyệt §10–§11 → plan.md → code phase 1.
