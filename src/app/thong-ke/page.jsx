import { getMonthlyStatistics } from '../../lib/db';

export const dynamic = 'force-dynamic';

export default async function StatisticsPage({ searchParams }) {
  const params = await searchParams;
  const selectedMonth = params?.month || new Date().toISOString().slice(0, 7);

  const { targetMonth, totals, byCategory } = await getMonthlyStatistics(selectedMonth);

  const totalIncome = Number(totals?.total_income || 0);
  const totalExpense = Number(totals?.total_expense || 0);
  const balance = totalIncome - totalExpense;

  return (
    <main style={{ maxWidth: 960, margin: '24px auto', padding: '0 16px' }}>
      <div style={{ display: 'flex', flexWrap: 'wrap', justifyContent: 'space-between', alignItems: 'center', gap: 12, marginBottom: 20 }}>
        <h1 style={{ fontSize: 24, margin: 0 }}>Thống kê thu chi tháng {targetMonth}</h1>

        {/* Bộ lọc tháng truy vấn lại CSDL */}
        <form method="GET" style={{ display: 'flex', gap: 8 }}>
          <input
            type="month"
            name="month"
            defaultValue={targetMonth}
            style={{ padding: '8px 10px', borderRadius: 8, border: '1px solid #cbd5e1', background: '#fff' }}
          />
          <button
            type="submit"
            style={{
              background: '#059669',
              color: '#fff',
              border: 'none',
              borderRadius: 8,
              padding: '8px 14px',
              fontWeight: 600,
              cursor: 'pointer',
            }}
          >
            Xem thống kê
          </button>
        </form>
      </div>

      {/* 3 Thẻ tổng hợp đọc từ PostgreSQL */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))', gap: 14, marginBottom: 24 }}>
        <div style={{ background: '#ecfdf5', border: '1px solid #a7f3d0', padding: 18, borderRadius: 12 }}>
          <div style={{ fontSize: 13, color: '#065f46' }}>Tổng thu nhập</div>
          <div style={{ fontSize: 22, fontWeight: 700, color: '#059669', marginTop: 4 }}>
            +{totalIncome.toLocaleString('vi-VN')} đ
          </div>
        </div>

        <div style={{ background: '#fef2f2', border: '1px solid #fecaca', padding: 18, borderRadius: 12 }}>
          <div style={{ fontSize: 13, color: '#991b1b' }}>Tổng chi tiêu</div>
          <div style={{ fontSize: 22, fontWeight: 700, color: '#dc2626', marginTop: 4 }}>
            -{totalExpense.toLocaleString('vi-VN')} đ
          </div>
        </div>

        <div style={{ background: '#fff', border: '1px solid #e2e8f0', padding: 18, borderRadius: 12 }}>
          <div style={{ fontSize: 13, color: '#475569' }}>Chênh lệch ({totals?.total_count || 0} giao dịch)</div>
          <div style={{ fontSize: 22, fontWeight: 700, color: '#0f172a', marginTop: 4 }}>
            {balance.toLocaleString('vi-VN')} đ
          </div>
        </div>
      </div>

      {/* Bảng thống kê chi tiết theo từng danh mục */}
      <div style={{ background: '#fff', borderRadius: 12, border: '1px solid #e2e8f0', padding: 20 }}>
        <h2 style={{ fontSize: 18, marginTop: 0, marginBottom: 14 }}>Chi tiết theo danh mục</h2>

        {byCategory.length === 0 ? (
          <p style={{ color: '#64748b', textAlign: 'center', padding: 16 }}>
            Chưa có giao dịch nào trong tháng {targetMonth}.
          </p>
        ) : (
          <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left' }}>
            <thead style={{ background: '#f1f5f9', fontSize: 13, color: '#475569' }}>
              <tr>
                <th style={{ padding: 10 }}>Danh mục</th>
                <th style={{ padding: 10 }}>Loại</th>
                <th style={{ padding: 10 }}>Số lượt</th>
                <th style={{ padding: 10, textAlign: 'right' }}>Tổng tiền</th>
              </tr>
            </thead>
            <tbody>
              {byCategory.map((row, idx) => (
                <tr key={idx} style={{ borderTop: '1px solid #e2e8f0', fontSize: 14 }}>
                  <td style={{ padding: 10, fontWeight: 500 }}>{row.category_name}</td>
                  <td style={{ padding: 10 }}>{row.type === 'income' ? 'Thu nhập' : 'Chi tiêu'}</td>
                  <td style={{ padding: 10 }}>{row.item_count}</td>
                  <td style={{ padding: 10, textAlign: 'right', fontWeight: 600 }}>
                    {Number(row.total_amount).toLocaleString('vi-VN')} đ
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </main>
  );
}