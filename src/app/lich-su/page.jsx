import Link from 'next/link';
import { getCategories, getFilteredTransactions } from '../../lib/db';

export const dynamic = 'force-dynamic';

export default async function HistoryPage({ searchParams }) {
  const params = await searchParams;
  const query = params?.q || '';
  const type = params?.type || '';
  const categoryId = params?.category || '';
  const month = params?.month || '';

  const [categories, transactions] = await Promise.all([
    getCategories(),
    getFilteredTransactions({ query, type, categoryId, month }),
  ]);

  return (
    <main style={{ maxWidth: 960, margin: '24px auto', padding: '0 16px' }}>
      <h1 style={{ fontSize: 24, marginBottom: 16 }}>Lịch sử giao dịch (CSDL PostgreSQL)</h1>

      {/* Bộ lọc thao tác người dùng */}
      <form
        method="GET"
        style={{
          display: 'grid',
          gridTemplateColumns: 'repeat(auto-fit, minmax(170px, 1fr))',
          gap: 10,
          background: '#fff',
          padding: 16,
          borderRadius: 12,
          border: '1px solid #e2e8f0',
          marginBottom: 20,
        }}
      >
        <input
          type="text"
          name="q"
          defaultValue={query}
          placeholder="Tìm ghi chú / danh mục..."
          style={{ padding: '8px 10px', borderRadius: 8, border: '1px solid #cbd5e1' }}
        />

        <select
          name="type"
          defaultValue={type}
          style={{ padding: '8px 10px', borderRadius: 8, border: '1px solid #cbd5e1' }}
        >
          <option value="">Tất cả loại (Thu & Chi)</option>
          <option value="expense">Khoản chi (expense)</option>
          <option value="income">Khoản thu (income)</option>
        </select>

        <select
          name="category"
          defaultValue={categoryId}
          style={{ padding: '8px 10px', borderRadius: 8, border: '1px solid #cbd5e1' }}
        >
          <option value="">Tất cả danh mục</option>
          {categories.map((cat) => (
            <option key={cat.id} value={cat.id}>
              {cat.name}
            </option>
          ))}
        </select>

        <input
          type="month"
          name="month"
          defaultValue={month}
          style={{ padding: '8px 10px', borderRadius: 8, border: '1px solid #cbd5e1' }}
        />

        <div style={{ display: 'flex', gap: 8 }}>
          <button
            type="submit"
            style={{
              flex: 1,
              background: '#059669',
              color: '#fff',
              border: 'none',
              borderRadius: 8,
              padding: '8px 14px',
              fontWeight: 600,
              cursor: 'pointer',
            }}
          >
            Lọc dữ liệu
          </button>
          <Link
            href="/lich-su"
            style={{
              padding: '8px 12px',
              borderRadius: 8,
              border: '1px solid #cbd5e1',
              textDecoration: 'none',
              color: '#334155',
              fontSize: 14,
            }}
          >
            Đặt lại
          </Link>
        </div>
      </form>

      {/* Bảng kết quả truy vấn CSDL */}
      <div style={{ background: '#fff', borderRadius: 12, border: '1px solid #e2e8f0', overflowX: 'auto' }}>
        {transactions.length === 0 ? (
          <p style={{ padding: 28, textAlign: 'center', color: '#64748b' }}>
            Không tìm thấy giao dịch nào khớp với bộ lọc hiện tại.
          </p>
        ) : (
          <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left' }}>
            <thead style={{ background: '#f1f5f9', fontSize: 13, color: '#475569' }}>
              <tr>
                <th style={{ padding: 12 }}>Ngày</th>
                <th style={{ padding: 12 }}>Danh mục</th>
                <th style={{ padding: 12 }}>Ghi chú</th>
                <th style={{ padding: 12 }}>Nguồn</th>
                <th style={{ padding: 12, textAlign: 'right' }}>Số tiền</th>
              </tr>
            </thead>
            <tbody>
              {transactions.map((item) => {
                const isIncome = item.type === 'income';
                return (
                  <tr key={item.id} style={{ borderTop: '1px solid #e2e8f0', fontSize: 14 }}>
                    <td style={{ padding: 12 }}>
                      {new Date(item.transaction_date).toLocaleDateString('vi-VN')}
                    </td>
                    <td style={{ padding: 12, fontWeight: 500 }}>
                      {item.category_name || 'Khác'}
                    </td>
                    <td style={{ padding: 12, color: '#475569' }}>{item.note || '—'}</td>
                    <td style={{ padding: 12, fontSize: 12, color: '#64748b' }}>{item.source_type}</td>
                    <td
                      style={{
                        padding: 12,
                        textAlign: 'right',
                        fontWeight: 600,
                        color: isIncome ? '#059669' : '#dc2626',
                      }}
                    >
                      {isIncome ? '+' : '-'}
                      {Number(item.amount).toLocaleString('vi-VN')} đ
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        )}
      </div>
    </main>
  );
}