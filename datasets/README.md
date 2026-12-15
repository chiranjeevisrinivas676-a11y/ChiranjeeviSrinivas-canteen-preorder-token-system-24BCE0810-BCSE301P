# Project Datasets

These CSV datasets define baseline data structures and realistic test records for the **Canteen Pre-order and Token System**. They support process planning in Experiment 1, database schema design in Experiment 3, DFD data dictionary definitions in Experiment 4, and automated boundary/peak-load test cases in Experiment 9.

| File | Records | Purpose | Key Attributes |
| --- | --- | --- | --- |
| `canteen_menu.csv` | 15 menu items | Catalog pricing, prep duration, daily stock, availability flags | `item_id`, `item_name`, `category`, `price_inr`, `prep_time_min`, `daily_stock`, `is_available` |
| `sample_orders.csv` | 15 sample orders | Pre-order workflow across `PAID`, `PENDING`, `FAILED`, and `REFUNDED` states plus idempotency keys | `order_id`, `student_reg_no`, `pickup_slot`, `total_inr`, `payment_status`, `order_status`, `token_no`, `idempotency_key` |
| `token_queue_log.csv` | 12 token entries | Peak-hour queue timing and counter assignment metrics | `token_no`, `order_id`, `pickup_slot`, `issued_at`, `ready_at`, `collected_at`, `queue_wait_min`, `counter_no` |
| `user_stories_backlog.csv` | 12 user stories | Initial product backlog for GitHub Projects / Agile board | `story_id`, `title`, `actor`, `priority`, `story_points`, `status`, `acceptance_criteria` |
