select
    o.order_id,
    o.status,
    p.payment_id,
    p.payment_status
from {{ ref('stg_orders') }} o
left join {{ ref('stg_payments') }} p
    on o.order_id = p.order_id
    and p.payment_status = 'success'
where o.status = 'completed'
  and p.payment_id is null