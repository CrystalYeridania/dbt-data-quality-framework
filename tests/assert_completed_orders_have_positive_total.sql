select *
from {{ ref('fct_sales') }}
where status = 'completed'
  and total_amount <= 0
