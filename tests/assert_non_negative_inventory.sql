select *
from {{ ref('stg_inventory') }}
where stock_quantity < 0