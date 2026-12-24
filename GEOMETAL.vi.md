# Khang Nguyen · Kiến trúc sư giải pháp

**Dữ liệu lớn, hạ tầng đám mây và tích hợp AI**

Tôi xây dựng Geometal để kỹ sư có thể tự kiểm chứng một quyết định kiến trúc. Từ một tình huống thực tế, bạn có thể vẽ luồng xử lý, chạy thử với dữ liệu mẫu, thay đổi một giả định và quan sát khi nào thiết kế gặp lỗi.

[English profile](https://github.com/nhkhangit) · [Geometal](https://geometal.store/) · [Thư viện Rust](https://github.com/nhkhangit/geometal-tools-rs/blob/master/README.vi.md) · [info@geometal.store](mailto:info@geometal.store)

## Một đơn hàng, ba lần báo giao thành công

Đối tác giao hàng gửi sự kiện `d1`. Cửa hàng đã cộng 10 điểm thì kết nối bị ngắt. Đối tác gửi lại `d1`, sau đó phát sinh `d2` cho cùng đơn. Nếu chỉ kiểm tra mã sự kiện, `d2` vẫn có thể làm khách nhận thêm điểm.

Tôi dùng hai khóa. Cặp `(cửa hàng, mã sự kiện)` ghi nhận thông báo đã xử lý. Cặp `(cửa hàng, mã đơn)` giới hạn mỗi đơn ở một lần cộng điểm. Trong bài Rust, ba thông báo chỉ cộng 10 điểm. Khi yêu cầu tiếp theo đổi thành 15 điểm, hệ thống báo xung đột để đối soát.

1. Xác định điều cần giữ đúng kể cả khi đối tác gửi lại yêu cầu. [Bài System Design](https://geometal.store/system-design/webhook)
2. Xem vì sao biên nhận, điểm thưởng và sự kiện chờ phát cần được ghi trong một giao dịch. [Bài học về outbox](https://sa.geometal.store/lessons/outbox-pattern-idempotency-key) · [Quyết định kiến trúc](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0006-idempotent-event-driven-apis-with-outbox.md)
3. Đánh dấu thời điểm cơ sở dữ liệu đã ghi xong nhưng đối tác chưa nhận phản hồi. [Bản vẽ đối soát](https://arch.geometal.store/blueprints/vietqr-vnpay-webhook-idempotent-reconciliation-architecture) · [Sửa sơ đồ Mermaid](https://tools.geometal.store/mermaid-sandbox#mau=webhook)
4. Chạy lại sự kiện và đọc từng kết quả. [Webhook Chaos](https://webhook.geometal.store/) · [Mã Rust](https://github.com/nhkhangit/geometal-tools-rs/blob/master/examples/one_order.rs)

```sh
git clone https://github.com/nhkhangit/geometal-tools-rs.git
cd geometal-tools-rs
cargo run --locked --example one_order
```

Thử khởi tạo lại `Ledger` sau mỗi lần nhận. Lịch sử trong bộ nhớ biến mất và phép kiểm tra lần gửi thứ hai sẽ thất bại. Với nhiều tiến trình, tôi đặt ràng buộc duy nhất cho khóa nghiệp vụ trong cơ sở dữ liệu. Mỗi bên nhận sự kiện từ outbox cũng phải xử lý được bản tin trùng.

## Ba hướng kỹ thuật

### Big Data · Khi nào số liệu đủ mới để ra quyết định?

Luồng Kafka cung cấp sự kiện mới cho cửa sổ tính theo từng khóa. Trong thiết kế chấm điểm, Flink cập nhật đặc trưng ngắn hạn và PySpark tính số liệu lịch sử theo lô. Hai luồng cần thống nhất cách tính đặc trưng và có ngưỡng chấp nhận dữ liệu cũ. [Quyết định kiến trúc](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0007-dual-path-streaming-and-low-latency-ml-serving.md) · [Mô hình cửa sổ trượt](https://github.com/nhkhangit/realtime-streaming-ml-blueprint/blob/main/src/streaming_ml/rules/window_engine.py)

Bài Rust mô phỏng một phân vùng, cửa sổ một phút và độ trễ watermark 30 giây. Một sự kiện đến khi cửa sổ đã đóng khiến kết quả trực tuyến là 2 đơn, trong khi tính lại theo lô được 3. Tăng độ trễ watermark và quan sát lúc nào chênh lệch biến mất. [Đối soát bằng Rust](https://github.com/nhkhangit/geometal-tools-rs/blob/master/examples/window_replay.rs) · [Kiểm thử luồng dữ liệu](https://github.com/nhkhangit/realtime-streaming-ml-blueprint/blob/main/tests/test_streaming_ml.py)

### Cloud · Mất một vùng khả dụng thì hệ thống còn đủ tải không?

Giả sử tải đỉnh là 9.259 yêu cầu/giây. Một bản sao xử lý được 1.000 yêu cầu/giây ở mức trễ mục tiêu. Giới hạn khai thác ở 70% cho ta 700 yêu cầu/giây mỗi bản sao. Cần 14 bản sao hoạt động, tức 7 ở mỗi vùng nếu chia đều ba vùng và muốn chịu được sự cố mất một vùng. Chi phí phần dự phòng là 7 bản sao. Hàng chờ kết nối cơ sở dữ liệu vẫn cần kiểm tra riêng. [Bài tính tải](https://github.com/nhkhangit/geometal-tools-rs/blob/master/examples/capacity_plan.rs) · [Thử số liệu khác](https://tools.geometal.store/capacity-estimator)

Với EKS, tôi mô tả luồng từ nhóm dịch vụ API tới tầng dữ liệu bằng chính sách Calico. Khi triển khai cần kiểm tra cả chiều ra của API và chiều vào của dịch vụ dữ liệu, so sánh độ trễ p99 và tỷ lệ lỗi 5xx trước và sau thay đổi. [Quy tắc truy cập](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/blob/main/calico/02-allow-api-to-kafka-postgres.yaml) · [Kiểm tra cấu hình](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/blob/main/scripts/verify_zero_trust.py) · [Cảnh báo Prometheus](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/blob/main/observability/prometheus-alerts.yaml)

### Tích hợp AI · Trợ lý được đọc gì và được làm gì?

Trong bản mẫu RAG, quyền của phòng ban giới hạn tập tài liệu trước khi kết hợp xếp hạng theo từ khóa và vector. Một kiểm thử đưa tài liệu nhân sự vào kho tìm kiếm rồi xác nhận người thuộc phòng kỹ thuật không nhận được tài liệu đó. [Thiết kế Bedrock và Milvus](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0008-enterprise-hybrid-rag-with-acl-and-reranking.md) · [Mã truy xuất](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit/blob/main/src/enterprise_rag/retrieval/hybrid_retriever.py) · [Kiểm thử quyền](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit/blob/main/tests/test_enterprise_rag.py)

Quyền đọc tồn kho và quyền hoàn tiền là hai quyết định riêng. Khi danh mục MCP mới thêm thao tác hoàn tiền, bài Rust phát hiện thay đổi. Trong AgentMesh, công cụ được cấu hình cần duyệt sẽ chuyển yêu cầu vào hàng chờ trước khi thực thi. [So sánh danh mục MCP](https://github.com/nhkhangit/geometal-tools-rs/blob/master/examples/mcp_review.rs) · [Xử lý phê duyệt](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-app/src/http.rs#L380)

## Hệ sinh thái Geometal

| Nhu cầu | Điểm bắt đầu |
| --- | --- |
| Học thiết kế hệ thống | Giải một tình huống, đọc bài học và sửa sơ đồ. [System Design](https://geometal.store/system-design) · [SA Hub](https://sa.geometal.store/roadmap) · [Architecture Studio](https://arch.geometal.store/) · [Thực hành Python](https://geometal.store/courses/3/doc-csv-xuat-json) |
| Kiểm thử và xử lý dữ liệu | Đối soát CSV, chạy lại API, xem kế hoạch PostgreSQL, thử gửi trùng và rà soát thay đổi công cụ AI. [Tools](https://tools.geometal.store/) · [RequestLab](https://requestlab.geometal.store/) · [PG Doctor](https://pg.geometal.store/) · [Webhook Chaos](https://webhook.geometal.store/) · [MCP Shield](https://mcp.geometal.store/) |
| Quản lý công việc | Ghi nhật ký, tổ chức phiên tập trung và đối chiếu thời gian với công việc đã hoàn thành. [InsightManager](https://insight.geometal.store/insight/) |
| AI cho doanh nghiệp | Tra cứu sản phẩm, trả lời theo quy định của cửa hàng và chuyển yêu cầu cần duyệt cho quản lý. [AgentMesh](https://agentmesh.geometal.store/) · [Mã Rust](https://github.com/nhkhangit/agentmesh-rs) · [Kết nối doanh nghiệp](https://github.com/nhkhangit/agentmesh-enterprise) |
| Chơi và khám phá | Chơi cờ, giải Sudoku hoặc khám phá thế giới 3D cùng bạn bè. [Geometal Games](https://games.geometal.store/) |

Tôi phát triển Geometal theo hướng mỗi bài học có tình huống mở đầu, sơ đồ có thể sửa, mã có thể chạy và tiêu chí để người học tự đánh giá kết quả. Các quyết định được ghi lại cùng phương án đã cân nhắc và hệ quả khi vận hành. [Kho quyết định kiến trúc](https://github.com/nhkhangit/geometal-adr-vault) · [21 module Rust](https://github.com/nhkhangit/geometal-tools-rs/blob/master/README.vi.md)
