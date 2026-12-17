set -e

set -a
. "$(dirname "$0")/Data-Science-0/ex00/.env"
set +a

psql() { docker exec -i postgres psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" -v ON_ERROR_STOP=1 "$@"; }
psql <Data-Science-0/ex02/table.sql
psql <Data-Science-0/ex03/automatic_table.sql
psql <Data-Science-0/ex04/items_table.sql
python Data-Science-1/ex01/customers_table.py
psql <Data-Science-1/ex02/remove_duplicates.sql
psql <Data-Science-1/ex03/fusion.sql
