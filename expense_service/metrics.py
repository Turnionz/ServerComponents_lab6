from opentelemetry import metrics

meter = metrics.get_meter("expense-service")

expenses_created_counter = meter.create_counter(
    name="expenses_created_total",
    description="Total number of created expenses",
    unit="1",
)

expense_operation_duration = meter.create_histogram(
    name="expense_operation_duration_seconds",
    description="Duration of expense service operations",
    unit="s",
)
