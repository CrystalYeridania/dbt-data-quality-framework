select
    cast(product_id as integer) as product_id,
    trim(product_name) as product_name,
    lower(trim(category)) as category,
    cast(price as decimal(10, 2)) as price
from {{ ref('products') }}
