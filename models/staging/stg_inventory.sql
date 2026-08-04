select
    cast(inventory_id as integer) as inventory_id,
    cast(product_id as integer) as product_id,
    cast(stock_quantity as integer) as stock_quantity,
    cast(last_updated as date) as last_updated
from {{ ref('inventory') }}