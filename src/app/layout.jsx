import Link from 'next/link';

export const metadata = {
  title: 'AI Smart Expense — Lịch sử & Thống kê',
  description: 'Trang đọc dữ liệu động từ PostgreSQL bằng Next.js',
};

export default function RootLayout({ children }) {
  return (
    <html lang="vi">
      <body style={{ fontFamily: 'system-ui, sans-serif', background: '#f8fafc', margin: 0, color: '#0f172a' }}>
        <header style={{ background: '#065f46', color: '#fff', padding: '14px 20px' }}>
          <div style={{ maxWidth: 960, margin: '0 auto', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <strong>AI Smart Expense (Next.js)</strong>
            <nav style={{ display: 'flex', gap: 16 }}>
              <Link href="/lich-su" style={{ color: '#fff', textDecoration: 'none' }}>Lịch sử giao dịch</Link>
              <Link href="/thong-ke" style={{ color: '#fff', textDecoration: 'none' }}>Thống kê tháng</Link>
            </nav>
          </div>
        </header>
        {children}
      </body>
    </html>
  );
}