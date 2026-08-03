select
    cast(customer_id as integer) as customer_id,
    trim(customer_name) as customer_name,
    lower(trim(email)) as email,
    cast(created_at as date) as created_at
from {{ ref('customers') }}
