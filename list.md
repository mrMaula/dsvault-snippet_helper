## 1. Data Loading & I/O

- Baca CSV/Excel/Parquet/JSON dengan dtype eksplisit dan parse dates

- Simpan DataFrame ke Parquet/CSV/SQLite secara aman (membuat folder tujuan otomatis)

- Baca file besar secara chunking / sampling baris awal atau acak

- Koneksi cepat ke SQLite / DuckDB / PostgreSQL dan jalankan kueri SQL ke DataFrame

- Ekspor hasil prediksi atau ringkasan evaluasi ke format CSV/JSON/Excel

## 2. Data Cleaning & Preprocessing

- Normalisasi nama kolom ke snake_case

- Audit missing values (jumlah dan persentase per kolom) serta tipe data

- Penanganan missing values dasar (drop kolom/baris berdasarkan threshold atau imputasi sederhana)

- Deteksi dan penghapusan baris duplikat (penuh atau berdasarkan subset kunci)

- Pembersihan teks dasar (hapus spasi berlebih, lowercasing, bersihkan karakter aneh)

- Normalisasi teks bahasa Indonesia (slang umum, singkatan, tanda baca berulang)

- Parsing format tanggal campuran dan format mata uang/angka Indonesia (Rp, jt, rb, koma/titik)

- Deteksi dan penanganan outlier (IQR, z-score, clipping / winsorization)

- Casting tipe data kolom numerik, kategorikal, boolean, dan datetime

- Ekstraksi fitur waktu (year, month, day, dayofweek, hour, is_weekend) dari kolom datetime

- Samarkan / masking data sensitif sederhana (email, nomor telepon, NIK/ID)

## 3. Exploratory Data Analysis (EDA)

- Ringkasan statistik deskriptif lengkap (mean, median, std, min, max, kuantil, skewness)

- Cek kardinalitas (nunique dan top value counts + proporsi) pada kolom kategorikal

- Matriks korelasi numerik dan daftar pasangan fitur dengan korelasi tinggi

- Cek ketidakseimbangan distribusi kelas target (class balance & rasio)

- Ringkasan data deret waktu (rentang tanggal, gap waktu, frekuensi observasi)

- Deteksi kebocoran / anomali awal (kolom konstan/1 nilai unik, ID unik per baris, kolom target mirip fitur)

## 4. Data Splitting & Validation Setup

- Train / test split standar (untuk regresi) atau stratified train / test split (untuk klasifikasi)

- Train / validation / test split (3-way split) dengan stratifikasi

- Group split (GroupKFold / GroupShuffleSplit) agar entitas yang sama (user_id, patient_id, group_id) tidak bocor antar-split

- Time-based split / rolling window untuk data deret waktu

- Setup cross-validation standar (KFold, StratifiedKFold, RepeatedStratifiedKFold)

## 5. Feature Engineering & Pipeline

- ColumnTransformer siap pakai (memisahkan pipeline numerik dan kategorikal)

- Pipeline preprocessing + model scikit-learn standar

- One-hot encoding / ordinal encoding aman untuk kategori baru (unknown categories)

- Target encoding atau frequency encoding untuk fitur ber-kardinalitas tinggi

- Scaling fitur numerik (StandardScaler, MinMaxScaler, RobustScaler)

- Polars / Pandas helper agregasi groupby multi-metrik (agg dengan nama kolom rapi)

## 6. Modeling & Baseline

- Baseline model klasifikasi cepat (LogisticRegression, RandomForestClassifier, HistGradientBoostingClassifier)

- Baseline model regresi cepat (LinearRegression / Ridge, RandomForestRegressor, HistGradientBoostingRegressor)

- Baseline model dummy (DummyClassifier / DummyRegressor) sebagai patokan minimum

- Cross-validation runner yang mencetak rata-rata dan standar deviasi skor tiap metrik

- Hyperparameter tuning cepat (GridSearchCV / RandomizedSearchCV / Optuna loop ringkas)

- Simpan dan muat model terlatih beserta metadata versi/fitur (joblib / pickle / metadata JSON)

## 7. Model Evaluation & Diagnostics

- Ringkasan metrik klasifikasi (accuracy, precision, recall, f1)

- Classification report dan ROC-AUC / PR-AUC untuk klasifikasi probabilistik

- Ringkasan metrik regresi (MAE, RMSE, MAPE, R²)

- Threshold tuning pada probabilitas klasifikasi untuk mengoptimalkan F1, precision, atau recall

- Analisis kesalahan prediksi (top false positives & top false negatives atau largest residuals)

- Learning curve dan validation curve untuk cek underfitting vs overfitting

- Feature importance bawaan model atau permutation importance

- SHAP summary & force/bar plot dasar untuk interpretasi model

## 8. Data Visualization

- Plot distribusi numerik (histogram + KDE / boxplot)

- Bar chart frekuensi kategori teratas (top-N categories)

- Heatmap matriks korelasi

- Confusion matrix plot (mentah dan ternormalisasi)

- ROC curve dan Precision-Recall curve plot

- Residual plot dan actual vs predicted scatter plot untuk regresi

- Time-series line plot dengan penanda rolling mean / anomali

- Horizontal bar chart untuk feature importance

## 9. Statistics & Experimentation

- Uji normalitas (Shapiro-Wilk / D'Agostino) dan uji beda dua kelompok (t-test / Mann-Whitney U)

- Uji beda multi-kelompok (ANOVA / Kruskal-Wallis) dan uji independensi kategorikal (Chi-square)

- Confidence interval dan bootstrap estimasi metrik/statistik

- Perhitungan sample size dan statistical power dasar untuk A/B testing

- Evaluasi hasil A/B test (conversion rate, lift, p-value, confidence interval)

## 10. Reproducibility & Workflow Utility

- Set global random seed (Python, NumPy, PyTorch jika ada)

- Timer / profiler eksekusi blok kode atau fungsi

- Cek versi package / environment penting sebelum menjalankan eksperimen

- Config loader sederhana (baca file YAML/TOML/JSON konfigurasi eksperimen)

- Batch inference helper yang menjalankan prediksi pada data baru dan menyusun tabel hasil
