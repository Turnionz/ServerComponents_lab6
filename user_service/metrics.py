from opentelemetry import metrics

meter = metrics.get_meter("user-service")

grpc_auth_requests_counter = meter.create_counter(
    name="grpc_auth_requests_total",
    description="Total number of gRPC token verification requests",
    unit="1",
)

auth_operation_duration = meter.create_histogram(
    name="auth_operation_duration_seconds",
    description="Duration of user auth verification",
    unit="s",
)
