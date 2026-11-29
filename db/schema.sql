-- =====================================================================
-- AI Smart Expense (Nhóm 6) — Lược đồ PostgreSQL (Supabase)
-- Khớp 1-1 với ERD trong README.md (mục "Thiết kế cơ sở dữ liệu"):
--   profiles, categories, transactions, budgets, savings_jars
--
-- TRẠNG THÁI: bản thiết kế. Ứng dụng hiện CHƯA đọc/ghi PostgreSQL
-- (dữ liệu đang lưu trong localStorage của trình duyệt).
--
-- Cách chạy trên Supabase: SQL Editor -> dán toàn bộ file -> Run.
-- Chạy lại nhiều lần vẫn an toàn (không nhân đôi danh mục mặc định).
-- profiles.id tham chiếu auth.users(id) do Supabase Auth quản lý
-- (mật khẩu do Supabase băm, ứng dụng không tự lưu mật khẩu).
-- =====================================================================

-- 1) Hồ sơ người dùng (1-1 với auth.users) -----------------------------
CREATE TABLE IF NOT EXISTS public.profiles (
    id          UUID PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,
    full_name   TEXT NOT NULL DEFAULT '' CHECK (char_length(full_name) <= 120),
    phone       TEXT CHECK (phone IS NULL OR phone ~ '^[0-9+ ]{8,15}$'),
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- 2) Danh mục thu/chi: is_default = TRUE và user_id NULL là danh mục dùng chung
CREATE TABLE IF NOT EXISTS public.categories (
    id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id     UUID REFERENCES public.profiles(id) ON DELETE CASCADE,
    name        TEXT NOT NULL CHECK (char_length(name) BETWEEN 1 AND 40),
    type        TEXT NOT NULL CHECK (type IN ('income', 'expense')),
    icon        TEXT NOT NULL DEFAULT '📦',
    is_default  BOOLEAN NOT NULL DEFAULT FALSE,
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    -- danh mục mặc định không có chủ; danh mục riêng phải có chủ
    CONSTRAINT categories_default_owner CHECK ((is_default AND user_id IS NULL) OR (NOT is_default AND user_id IS NOT NULL)),
    -- NULLS NOT DISTINCT (PostgreSQL 15+): chặn trùng cả với danh mục mặc định
    CONSTRAINT categories_unique_name UNIQUE NULLS NOT DISTINCT (user_id, name, type)
);

-- 3) Giao dịch thu/chi -----------------------------------------------
CREATE TABLE IF NOT EXISTS public.transactions (
    id                UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id           UUID NOT NULL REFERENCES public.profiles(id) ON DELETE CASCADE,
    category_id       UUID NOT NULL REFERENCES public.categories(id) ON DELETE RESTRICT,
    type              TEXT NOT NULL CHECK (type IN ('income', 'expense')),
    amount            NUMERIC(15, 0) NOT NULL CHECK (amount > 0),
    note              TEXT NOT NULL DEFAULT '' CHECK (char_length(note) <= 80),
    source_type       TEXT NOT NULL DEFAULT 'manual' CHECK (source_type IN ('manual', 'ai_text', 'ai_receipt')),
    transaction_date  DATE NOT NULL DEFAULT CURRENT_DATE,
    created_at        TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS transactions_user_date_idx ON public.transactions (user_id, transaction_date DESC);
CREATE INDEX IF NOT EXISTS transactions_category_idx  ON public.transactions (category_id);

-- 4) Ngân sách theo tháng cho từng danh mục chi -------------------------
CREATE TABLE IF NOT EXISTS public.budgets (
    id             UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id        UUID NOT NULL REFERENCES public.profiles(id) ON DELETE CASCADE,
    category_id    UUID NOT NULL REFERENCES public.categories(id) ON DELETE CASCADE,
    month_year     TEXT NOT NULL CHECK (month_year ~ '^[0-9]{4}-(0[1-9]|1[0-2])$'),  -- dạng YYYY-MM
    monthly_limit  NUMERIC(15, 0) NOT NULL CHECK (monthly_limit > 0),
    created_at     TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT budgets_one_per_month UNIQUE (user_id, category_id, month_year)
);

-- 5) Hũ tiết kiệm ------------------------------------------------------
CREATE TABLE IF NOT EXISTS public.savings_jars (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id         UUID NOT NULL REFERENCES public.profiles(id) ON DELETE CASCADE,
    name            TEXT NOT NULL CHECK (char_length(name) BETWEEN 1 AND 60),
    icon            TEXT NOT NULL DEFAULT '🏺',
    target_amount   NUMERIC(15, 0) NOT NULL CHECK (target_amount > 0),
    current_amount  NUMERIC(15, 0) NOT NULL DEFAULT 0 CHECK (current_amount >= 0),
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- 6) Tự tạo profiles khi có tài khoản mới (Supabase Auth) ----------------
CREATE OR REPLACE FUNCTION public.handle_new_user()
RETURNS TRIGGER LANGUAGE plpgsql SECURITY DEFINER SET search_path = '' AS $$
BEGIN
  INSERT INTO public.profiles (id, full_name)
  VALUES (NEW.id, LEFT(COALESCE(NEW.raw_user_meta_data ->> 'full_name', ''), 120))
  ON CONFLICT (id) DO NOTHING;
  RETURN NEW;
END;
$$;
DROP TRIGGER IF EXISTS on_auth_user_created ON auth.users;
CREATE TRIGGER on_auth_user_created AFTER INSERT ON auth.users
  FOR EACH ROW EXECUTE FUNCTION public.handle_new_user();

-- 7) Row Level Security: mỗi người chỉ đọc/ghi dữ liệu của chính mình ------
ALTER TABLE public.profiles     ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.categories   ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.transactions ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.budgets      ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.savings_jars ENABLE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS profiles_own ON public.profiles;
CREATE POLICY profiles_own ON public.profiles FOR ALL TO authenticated USING (id = auth.uid()) WITH CHECK (id = auth.uid());

DROP POLICY IF EXISTS categories_read ON public.categories;
DROP POLICY IF EXISTS categories_write_own ON public.categories;
CREATE POLICY categories_read ON public.categories FOR SELECT TO authenticated USING (is_default OR user_id = auth.uid());
CREATE POLICY categories_write_own ON public.categories FOR ALL TO authenticated
  USING (user_id = auth.uid()) WITH CHECK (user_id = auth.uid() AND NOT is_default);

DROP POLICY IF EXISTS transactions_own ON public.transactions;
CREATE POLICY transactions_own ON public.transactions FOR ALL TO authenticated
  USING (user_id = auth.uid())
  WITH CHECK (user_id = auth.uid() AND EXISTS (
    SELECT 1 FROM public.categories c
    WHERE c.id = category_id AND c.type = transactions.type AND (c.is_default OR c.user_id = auth.uid())));

DROP POLICY IF EXISTS budgets_own ON public.budgets;
CREATE POLICY budgets_own ON public.budgets FOR ALL TO authenticated
  USING (user_id = auth.uid())
  WITH CHECK (user_id = auth.uid() AND EXISTS (
    SELECT 1 FROM public.categories c
    WHERE c.id = category_id AND c.type = 'expense' AND (c.is_default OR c.user_id = auth.uid())));

DROP POLICY IF EXISTS savings_jars_own ON public.savings_jars;
CREATE POLICY savings_jars_own ON public.savings_jars FOR ALL TO authenticated
  USING (user_id = auth.uid()) WITH CHECK (user_id = auth.uid());

-- 8) Danh mục mặc định (khớp tên danh mục trên giao diện public/index.html) --
INSERT INTO public.categories (user_id, name, type, icon, is_default) VALUES
    (NULL, 'Ăn uống',   'expense', '🍜', TRUE),
    (NULL, 'Di chuyển', 'expense', '🚌', TRUE),
    (NULL, 'Mua sắm',   'expense', '🛍️', TRUE),
    (NULL, 'Hóa đơn',   'expense', '🧾', TRUE),
    (NULL, 'Giải trí',  'expense', '🎮', TRUE),
    (NULL, 'Học tập',   'expense', '📚', TRUE),
    (NULL, 'Sức khỏe',  'expense', '💊', TRUE),
    (NULL, 'Khác',      'expense', '📦', TRUE),
    (NULL, 'Lương',     'income',  '💼', TRUE),
    (NULL, 'Làm thêm',  'income',  '⏱️', TRUE),
    (NULL, 'Thưởng',    'income',  '🎁', TRUE),
    (NULL, 'Khác',      'income',  '📦', TRUE)
ON CONFLICT ON CONSTRAINT categories_unique_name DO NOTHING;
