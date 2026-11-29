import postgres from 'postgres';

const connectionString = process.env.POSTGRES_URL || process.env.DATABASE_URL;

const sql = postgres(connectionString, {
  ssl: 'require',
  prepare: false, // Tránh lỗi kết nối pooler trên Supabase (cổng 6543)
});

// Lấy danh sách danh mục từ CSDL để đổ vào bộ lọc
export async function getCategories() {
  return await sql`
    SELECT id, name, type
    FROM public.categories
    ORDER BY name ASC
  `;
}

// Trang 1: Truy vấn danh sách giao dịch động theo bộ lọc người dùng
export async function getFilteredTransactions({
  query = '',
  type = '',
  categoryId = '',
  month = '',
}) {
  const searchPattern = `%${query}%`;

  return await sql`
    SELECT
      t.id,
      t.type,
      t.amount,
      t.note,
      t.source_type,
      t.transaction_date,
      c.name AS category_name
    FROM public.transactions t
    LEFT JOIN public.categories c ON t.category_id = c.id
    WHERE
      (${query} = '' OR t.note ILIKE ${searchPattern} OR c.name ILIKE ${searchPattern})
      AND (${type} = '' OR t.type = ${type})
      AND (${categoryId} = '' OR t.category_id::text = ${categoryId})
      AND (${month} = '' OR TO_CHAR(t.transaction_date, 'YYYY-MM') = ${month})
    ORDER BY t.transaction_date DESC, t.created_at DESC
  `;
}

// Trang 2: Truy vấn dữ liệu tổng hợp thu/chi & danh mục theo tháng từ CSDL
export async function getMonthlyStatistics(month) {
  const targetMonth = month || new Date().toISOString().slice(0, 7);

  const [totals] = await sql`
    SELECT
      COALESCE(SUM(CASE WHEN type = 'income' THEN amount ELSE 0 END), 0)::numeric AS total_income,
      COALESCE(SUM(CASE WHEN type = 'expense' THEN amount ELSE 0 END), 0)::numeric AS total_expense,
      COUNT(*)::int AS total_count
    FROM public.transactions
    WHERE TO_CHAR(transaction_date, 'YYYY-MM') = ${targetMonth}
  `;

  const byCategory = await sql`
    SELECT
      COALESCE(c.name, 'Chưa phân loại') AS category_name,
      t.type,
      COUNT(*)::int AS item_count,
      COALESCE(SUM(t.amount), 0)::numeric AS total_amount
    FROM public.transactions t
    LEFT JOIN public.categories c ON t.category_id = c.id
    WHERE TO_CHAR(t.transaction_date, 'YYYY-MM') = ${targetMonth}
    GROUP BY c.name, t.type
    ORDER BY total_amount DESC
  `;

  return { targetMonth, totals, byCategory };
}