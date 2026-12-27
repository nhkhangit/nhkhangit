# Khang Nguyen

**Tích hợp hệ thống** · **Dữ liệu lớn** · **Ứng dụng AI**

Tôi có **5 năm kinh nghiệm trong ngành CNTT** và hiện là **Kiến trúc sư giải pháp (Solution Architect)**. Tôi xây dựng [Geometal](https://geometal.store/) để chia sẻ những bài học từ công việc qua các ví dụ thực hành. Bạn có thể xem sơ đồ kiến trúc, chạy thử mã nguồn và kiểm tra cách hệ thống phản ứng khi gặp sự cố.

[English profile](https://github.com/nhkhangit) · [Quyết định kiến trúc](https://github.com/nhkhangit/geometal-adr-vault) · [Thư viện Rust](https://github.com/nhkhangit/geometal-tools-rs/blob/master/README.vi.md) · [info@geometal.store](mailto:info@geometal.store)

## Chuyên môn kỹ thuật

| Lĩnh vực | Kỹ năng và ví dụ thực hành |
| --- | --- |
| **Kiến trúc giải pháp** | [Thiết kế hệ thống](https://geometal.store/system-design) · Hệ thống phân tán · [Microservices](https://github.com/nhkhangit/rust-modular-ddd-blueprint/blob/main/bench/README.md#keep-one-writer-through-the-read-split) · [Domain-Driven Design (DDD)](https://github.com/nhkhangit/rust-modular-ddd-blueprint) |
| **Tích hợp hệ thống** | [Kiến trúc hướng sự kiện](https://github.com/nhkhangit/event-driven-openapi-blueprint/blob/main/kafka/events-schema.json) · REST API · [OpenAPI](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-core/src/adapters/openapi.rs) · Webhook · [Transactional Outbox](https://github.com/nhkhangit/event-driven-openapi-blueprint/blob/main/src/main/java/com/geometal/openapi/events/OutboxPublisher.java) |
| **Dữ liệu lớn** | [Xử lý luồng](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0007-dual-path-streaming-and-low-latency-ml-serving.md) với Apache Kafka và Apache Flink · [Xử lý theo lô](https://github.com/nhkhangit/realtime-streaming-ml-blueprint/blob/main/lab/batch/pom.xml#L11-L26) với Apache Spark và Apache Iceberg |
| **Ứng dụng AI** | AI tạo sinh · [Retrieval-Augmented Generation (RAG)](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit/blob/main/src/enterprise_rag/retrieval/hybrid_retriever.py) · Cơ sở dữ liệu vector Milvus · [AI Agent](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-core/src/a2a/tracer.rs) · [Model Context Protocol (MCP)](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-core/src/mcp/protocol.rs) |
| **Hạ tầng đám mây** | [AWS EKS và Kubernetes](https://github.com/nhkhangit/aws-eks-calico-security-blueprint) · [Docker](https://github.com/nhkhangit/agentmesh-rs/blob/main/docker-compose.yml) · [CI/CD với GitHub Actions](https://github.com/nhkhangit/agentmesh-rs/blob/main/.github/workflows/release.yml) · Prometheus · Grafana |

## Bài toán kiến trúc trên Geometal

### Cô lập lỗi khi một API phản hồi chậm

Trong AgentMesh, tôi cấu hình [bộ kết nối OpenAPI bằng Rust](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-core/src/adapters/openapi.rs) để chỉ gọi các máy chủ được phép và giới hạn thời gian chờ ở 5 giây. [Circuit breaker](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-core/src/governance/resilience.rs) theo dõi lỗi trên từng máy chủ. Nếu một máy chủ liên tục phản hồi quá chậm, bộ kết nối tạm ngừng gửi yêu cầu đến đó và vẫn tiếp tục gọi các máy chủ khác.

<details>
<summary>Thực hành với Rust · Vì sao API còn đủ tài nguyên mà yêu cầu vẫn phải chờ?</summary>

Trong [bài mô phỏng](https://github.com/nhkhangit/geometal-tools-rs/blob/master/examples/capacity_plan.rs), một khóa trong PostgreSQL chặn các lệnh ghi trong 2 giây. Các lệnh đang chờ khóa chiếm dần 40 kết nối còn trống. Khi hết kết nối, các yêu cầu mới phải xếp hàng ngay cả khi các máy chủ API vẫn đủ sức xử lý.

```sh
git clone https://github.com/nhkhangit/geometal-tools-rs.git
cd geometal-tools-rs
cargo run --locked --example capacity_plan
```

Theo dõi hai giá trị trong [hàm `lock_queue`](https://github.com/nhkhangit/geometal-tools-rs/blob/master/src/pg_doctor/mod.rs#L143-L159). `occupied` là số kết nối đang bị chiếm, còn `waiting_for_pool` là số yêu cầu đang chờ lấy kết nối. Bạn có thể thử thay đổi thời gian giữ khóa trong [PG Doctor](https://pg.geometal.store/) và quan sát khi nào hàng chờ bắt đầu tăng.

</details>

### Khôi phục luồng dữ liệu sau sự cố

Trong [bài thực hành Kafka và Flink](https://github.com/nhkhangit/realtime-streaming-ml-blueprint/blob/main/lab/replay.py#L57-L74), tôi dừng một tiến trình sau khi Flink lưu checkpoint. Khi khởi động lại, tôi so sánh các bộ đếm vừa khôi phục với giá trị đã lưu ở checkpoint đó. Sau đó, tôi dùng Spark tính lại kết quả từ các sự kiện gốc để kiểm tra xem có bản ghi nào bị thiếu hoặc lặp lại hay không.

<details>
<summary>Kết hợp xử lý theo luồng và theo lô</summary>

Flink cập nhật số liệu theo từng khóa trong cửa sổ trượt. PySpark tính các giá trị tham chiếu từ dữ liệu lịch sử. Nếu hai bên tính cùng một đặc trưng theo hai cách khác nhau, mô hình có thể nhận đầu vào khác với lúc huấn luyện. Tôi dùng chung quy tắc chuẩn hóa đặc trưng cho cả hai luồng. [Quyết định kiến trúc](https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/0007-dual-path-streaming-and-low-latency-ml-serving.md)

</details>

### Phân quyền cho trợ lý AI

Trong ví dụ về RAG, tôi [lọc tài liệu theo phòng ban](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit/blob/main/src/enterprise_rag/retrieval/hybrid_retriever.py#L31-L57) trước khi xếp hạng kết quả. [Bài kiểm thử](https://github.com/nhkhangit/enterprise-rag-bedrock-milvus-kit/blob/main/tests/test_enterprise_rag.py#L43-L57) xác nhận người dùng thuộc phòng kỹ thuật chỉ thấy tài liệu họ được phép đọc, kể cả khi tài liệu của phòng khác chứa đúng từ khóa.

Trong AgentMesh, mỗi lần trợ lý gọi công cụ qua MCP, hệ thống [kiểm tra quyền theo vai trò của trợ lý](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-core/src/mcp/policy.rs). Với công cụ cần người phê duyệt, hệ thống trả về trạng thái `pending_approval` và chờ duyệt trước khi thực thi. [Luồng phê duyệt](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-app/src/http.rs#L353-L414)

## Geometal Incident Lab (Dự kiến)

**Cùng là lỗi HTTP 504, làm sao phân biệt kết nối mạng chậm với truy vấn đang chờ khóa trong PostgreSQL?**

Tôi dự định mô phỏng cả hai tình huống. Người học sẽ dùng trace ID để lần theo một yêu cầu qua các dịch vụ và so sánh thời gian kết nối của gateway với thời gian chờ khóa trong PostgreSQL. Sau khi xử lý, họ sẽ chạy lại kịch bản để kiểm chứng cách khắc phục.

Kafka sẽ tiếp nhận log và trace từ OpenTelemetry, Flink sẽ phát hiện độ trễ tăng đột biến, còn Spark sẽ dựng lại diễn biến sự cố từ dữ liệu đã lưu. Khi gợi ý bước kiểm tra tiếp theo, trợ lý AI sẽ trích dẫn dòng log và span liên quan.

## Hệ sinh thái Geometal

| Nhu cầu | Điểm bắt đầu |
| --- | --- |
| Học thiết kế hệ thống | Giải một tình huống, đọc bài học và sửa sơ đồ. [System Design](https://geometal.store/system-design) · [SA Hub](https://sa.geometal.store/roadmap) · [Architecture Studio](https://arch.geometal.store/) · [Thực hành Python](https://geometal.store/courses/3/doc-csv-xuat-json) |
| Kiểm thử API và cơ sở dữ liệu | Gửi lại yêu cầu API, đọc kế hoạch thực thi truy vấn và mô phỏng hàng chờ kết nối PostgreSQL. [Tools](https://tools.geometal.store/) · [RequestLab](https://requestlab.geometal.store/) · [PG Doctor](https://pg.geometal.store/) |
| Quản lý công việc | Ghi nhật ký, tổ chức phiên tập trung và đối chiếu thời gian với công việc đã hoàn thành. [InsightManager](https://insight.geometal.store/insight/) |
| Kiểm tra quyền của trợ lý AI | Xem công cụ được gọi, vai trò của trợ lý, kết quả và thời gian thực thi. [MCP Shield](https://mcp.geometal.store/) · [Nhật ký AgentMesh](https://github.com/nhkhangit/agentmesh-rs/blob/main/crates/agentmesh-core/src/mcp/inspector.rs) |
| Chơi và khám phá | Chơi cờ, giải Sudoku hoặc khám phá thế giới 3D cùng bạn bè. [Geometal Games](https://games.geometal.store/) |

<details>
<summary>Ví dụ về hạ tầng đám mây · Hệ thống còn đủ tải khi mất một vùng khả dụng không?</summary>

Trong bài mô phỏng, hệ thống cần 14 bản sao hoạt động để đáp ứng tải đỉnh. Tôi phân bổ 7 bản sao ở mỗi vùng trong 3 vùng khả dụng. Khi một vùng gặp sự cố, hai vùng còn lại vẫn có đủ 14 bản sao. Bài thực hành cũng cho thấy vì sao cần kiểm tra riêng hàng chờ kết nối đến cơ sở dữ liệu. [Bài tính tải](https://github.com/nhkhangit/geometal-tools-rs/blob/master/examples/capacity_plan.rs) · [Thử số liệu khác](https://tools.geometal.store/capacity-estimator)

Với EKS, tôi mô tả luồng từ nhóm dịch vụ API tới tầng dữ liệu bằng chính sách Calico. Khi triển khai cần kiểm tra cả chiều ra của API và chiều vào của dịch vụ dữ liệu, so sánh độ trễ p99 và tỷ lệ lỗi 5xx trước và sau thay đổi. [Quy tắc truy cập](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/blob/main/calico/02-allow-api-to-kafka-postgres.yaml) · [Kiểm tra cấu hình](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/blob/main/scripts/verify_zero_trust.py) · [Cảnh báo Prometheus](https://github.com/nhkhangit/aws-eks-calico-security-blueprint/blob/main/observability/prometheus-alerts.yaml)

</details>
