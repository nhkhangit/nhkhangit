# Khang Nguyen

**Tích hợp hệ thống** · **Dữ liệu lớn** · **Ứng dụng AI**

Tôi có **5 năm kinh nghiệm trong ngành CNTT** và hiện là **Kiến trúc sư giải pháp (Solution Architect)**. Tôi xây dựng [Geometal](https://geometal.store/) để chia sẻ những bài học từ công việc qua các ví dụ thực hành. Bạn có thể xem sơ đồ kiến trúc, chạy thử mã nguồn và kiểm tra cách hệ thống phản ứng khi gặp sự cố.

[English profile](https://github.com/nhkhangit) · [Quyết định kiến trúc](https://github.com/nhkhangit/geometal-adr-vault) · [Thư viện Rust](https://github.com/nhkhangit/geometal-tools-rs/blob/master/README.vi.md) · [info@geometal.store](mailto:info@geometal.store)

## Chuyên môn kỹ thuật

| Lĩnh vực | Kỹ năng và ví dụ thực hành |
| --- | --- |
| **Kiến trúc giải pháp** | [Thiết kế hệ thống](https://geometal.store/system-design) · Hệ thống phân tán · [Microservices](https://arch.geometal.store/blueprints/saga-pattern-orchestration-vs-choreography-microservices) · [Domain-Driven Design (DDD)](https://github.com/nhkhangit/rust-modular-ddd-blueprint) |
| **Tích hợp hệ thống** | [Kiến trúc hướng sự kiện](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0006-idempotent-event-driven-apis-with-outbox.md) · REST API · [OpenAPI](https://github.com/nhkhangit/event-driven-openapi-blueprint/blob/main/openapi/partner-payments-v1.yaml) · Webhook · Transactional Outbox |
| **Dữ liệu lớn** | [Xử lý luồng](https://github.com/nhkhangit/realtime-streaming-ml-blueprint/blob/main/lab/stream/src/main/java/store/geometal/Rewards.java) với Apache Kafka và Apache Flink · [Xử lý theo lô](https://github.com/nhkhangit/realtime-streaming-ml-blueprint/blob/main/lab/batch/src/main/java/store/geometal/Reconcile.java) với Apache Spark và Apache Iceberg |
| **Ứng dụng AI** | AI tạo sinh · [Retrieval-Augmented Generation (RAG)](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit) · Cơ sở dữ liệu vector Milvus · [AI Agent](https://github.com/nhkhangit/agentmesh-enterprise) · [Model Context Protocol (MCP)](https://github.com/nhkhangit/agentmesh-rs) |
| **Hạ tầng đám mây** | [AWS EKS và Kubernetes](https://github.com/nhkhangit/aws-eks-calico-security-blueprint) · [Docker](https://github.com/nhkhangit/agentmesh-rs/blob/main/docker-compose.yml) · [CI/CD với GitHub Actions](https://github.com/nhkhangit/agentmesh-rs/blob/main/.github/workflows/release.yml) · Prometheus · Grafana |

## Bài toán kiến trúc trên Geometal

### Xử lý yêu cầu gửi lại từ đối tác

Khi đối tác gửi lại yêu cầu vì quá thời gian chờ, [API mẫu](https://github.com/nhkhangit/event-driven-openapi-blueprint) trả về kết quả ban đầu nếu `Idempotency-Key` và nội dung đều khớp. Nếu đối tác dùng lại khóa nhưng thay đổi nội dung, API trả về `409 Conflict`. Tôi dùng [transactional outbox](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0006-idempotent-event-driven-apis-with-outbox.md) để ghi thay đổi nghiệp vụ và sự kiện trong cùng một giao dịch, sau đó gửi sự kiện sang Kafka.

<details>
<summary>Thực hành với Rust · Một đơn hàng, ba lần báo giao thành công</summary>

Đối tác giao hàng gửi sự kiện `d1`. Cửa hàng đã cộng 10 điểm thì kết nối bị ngắt. Đối tác gửi lại `d1`, sau đó phát sinh `d2` cho cùng đơn. Nếu chỉ kiểm tra mã sự kiện, `d2` vẫn có thể khiến khách nhận thêm điểm.

Tôi dùng hai khóa. Cặp `(cửa hàng, mã sự kiện)` ghi nhận thông báo đã xử lý. Cặp `(cửa hàng, mã đơn)` đảm bảo mỗi đơn chỉ được cộng điểm một lần. Trong bài Rust, ba thông báo chỉ cộng 10 điểm. Khi yêu cầu tiếp theo đổi thành 15 điểm, hệ thống báo xung đột để đối soát.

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

</details>

### Khôi phục luồng dữ liệu sau sự cố

Trong [bài thực hành Kafka và Flink](https://github.com/nhkhangit/realtime-streaming-ml-blueprint/blob/main/lab/README.md), tôi dừng một tiến trình Flink khi hệ thống đang cộng điểm cho khách hàng, rồi khôi phục từ checkpoint. Tôi dùng Spark để tính lại điểm theo lô từ dữ liệu gốc. Trong [lần chạy mẫu](https://github.com/nhkhangit/realtime-streaming-ml-blueprint/blob/main/lab/evidence/million.json), kết quả của hai cách xử lý khớp nhau ở từng sự kiện.

<details>
<summary>Thực hành với dữ liệu đến muộn và đối soát theo lô</summary>

Luồng Kafka cung cấp sự kiện mới cho cửa sổ tính theo từng khóa. Trong thiết kế chấm điểm, Flink cập nhật đặc trưng ngắn hạn và PySpark tính số liệu lịch sử theo lô. Hai luồng cần thống nhất cách tính đặc trưng và có ngưỡng chấp nhận dữ liệu cũ. [Quyết định kiến trúc](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0007-dual-path-streaming-and-low-latency-ml-serving.md) · [Mô hình cửa sổ trượt](https://github.com/nhkhangit/realtime-streaming-ml-blueprint/blob/main/src/streaming_ml/rules/window_engine.py)

Bài Rust mô phỏng một phân vùng, cửa sổ một phút và độ trễ watermark 30 giây. Một sự kiện đến khi cửa sổ đã đóng khiến kết quả trực tuyến là 2 đơn, trong khi tính lại theo lô được 3. Tăng độ trễ watermark và quan sát lúc nào chênh lệch biến mất. [Đối soát bằng Rust](https://github.com/nhkhangit/geometal-tools-rs/blob/master/examples/window_replay.rs) · [Kiểm thử luồng dữ liệu](https://github.com/nhkhangit/realtime-streaming-ml-blueprint/blob/main/tests/test_streaming_ml.py)

</details>

### Phân quyền cho trợ lý AI

Trong ví dụ về RAG, tôi lọc tài liệu theo quyền của từng phòng ban trước khi xếp hạng kết quả tìm kiếm. Bài kiểm thử xác nhận người dùng thuộc phòng kỹ thuật chỉ thấy tài liệu họ được phép đọc, kể cả khi tài liệu mật của phòng nhân sự chứa đúng từ khóa. [Thiết kế Bedrock và Milvus](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0008-enterprise-hybrid-rag-with-acl-and-reranking.md) · [Mã truy xuất](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit/blob/main/src/enterprise_rag/retrieval/hybrid_retriever.py) · [Kiểm thử quyền](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit/blob/main/tests/test_enterprise_rag.py)

Trong AgentMesh, tôi có thể cấu hình để trợ lý tự tra cứu tồn kho nhưng cần quản lý duyệt trước khi hoàn tiền. Ví dụ bằng Rust cho thấy cách phát hiện một công cụ mới trong danh mục MCP để rà soát quyền trước khi kích hoạt. [So sánh danh mục MCP](https://github.com/nhkhangit/geometal-tools-rs/blob/master/examples/mcp_review.rs) · [Xử lý phê duyệt](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-app/src/http.rs#L380)

## Hệ sinh thái Geometal

| Nhu cầu | Điểm bắt đầu |
| --- | --- |
| Học thiết kế hệ thống | Giải một tình huống, đọc bài học và sửa sơ đồ. [System Design](https://geometal.store/system-design) · [SA Hub](https://sa.geometal.store/roadmap) · [Architecture Studio](https://arch.geometal.store/) · [Thực hành Python](https://geometal.store/courses/3/doc-csv-xuat-json) |
| Kiểm thử và xử lý dữ liệu | Đối soát CSV, chạy lại API, xem kế hoạch PostgreSQL, thử gửi trùng và rà soát thay đổi công cụ AI. [Tools](https://tools.geometal.store/) · [RequestLab](https://requestlab.geometal.store/) · [PG Doctor](https://pg.geometal.store/) · [Webhook Chaos](https://webhook.geometal.store/) · [MCP Shield](https://mcp.geometal.store/) |
| Quản lý công việc | Ghi nhật ký, tổ chức phiên tập trung và đối chiếu thời gian với công việc đã hoàn thành. [InsightManager](https://insight.geometal.store/insight/) |
| AI cho doanh nghiệp | Tra cứu sản phẩm, trả lời theo quy định của cửa hàng và chuyển yêu cầu cần duyệt cho quản lý. [AgentMesh](https://agentmesh.geometal.store/) · [Mã Rust](https://github.com/nhkhangit/agentmesh-rs) · [Kết nối doanh nghiệp](https://github.com/nhkhangit/agentmesh-enterprise) |
| Chơi và khám phá | Chơi cờ, giải Sudoku hoặc khám phá thế giới 3D cùng bạn bè. [Geometal Games](https://games.geometal.store/) |

<details>
<summary>Ví dụ về hạ tầng đám mây · Hệ thống còn đủ tải khi mất một vùng khả dụng không?</summary>

Trong bài mô phỏng, hệ thống cần 14 bản sao hoạt động để đáp ứng tải đỉnh. Tôi phân bổ 7 bản sao ở mỗi vùng trong 3 vùng khả dụng. Khi một vùng gặp sự cố, hai vùng còn lại vẫn có đủ 14 bản sao. Bài thực hành cũng cho thấy vì sao cần kiểm tra riêng hàng chờ kết nối đến cơ sở dữ liệu. [Bài tính tải](https://github.com/nhkhangit/geometal-tools-rs/blob/master/examples/capacity_plan.rs) · [Thử số liệu khác](https://tools.geometal.store/capacity-estimator)

Với EKS, tôi mô tả luồng từ nhóm dịch vụ API tới tầng dữ liệu bằng chính sách Calico. Khi triển khai cần kiểm tra cả chiều ra của API và chiều vào của dịch vụ dữ liệu, so sánh độ trễ p99 và tỷ lệ lỗi 5xx trước và sau thay đổi. [Quy tắc truy cập](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/blob/main/calico/02-allow-api-to-kafka-postgres.yaml) · [Kiểm tra cấu hình](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/blob/main/scripts/verify_zero_trust.py) · [Cảnh báo Prometheus](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/blob/main/observability/prometheus-alerts.yaml)

</details>
