select
    cast(payment_id as integer) as payment_id,
    cast(order_id as integer) as order_id,
    lower(trim(payment_method)) as payment_method,
    cast(amount as decimal(10, 2)) as amount,
    lower(trim(payment_status)) as payment_status,
    cast(payment_date as date) as payment_date
from {{ ref('payments') }}