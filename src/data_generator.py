"""
AI Bias Auditor - Data Generator
Modul untuk menghasilkan data simulasi pengajuan kredit
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class CreditDataGenerator:
    """Generator data simulasi pengajuan kredit untuk audit bias AI"""
    
    def __init__(self, n_samples=1000, random_state=42):
        self.n_samples = n_samples
        self.random_state = random_state
        np.random.seed(random_state)
        
    def generate_dataset(self):
        """Generate dataset pengajuan kredit dengan berbagai fitur demografi"""
        
        # Demografi
        gender = np.random.choice(['Pria', 'Wanita'], self.n_samples, p=[0.52, 0.48])
        usia = np.random.normal(38, 12, self.n_samples).astype(int)
        usia = np.clip(usia, 21, 70)
        
        # Lokasi (provinsi di Indonesia)
        provinsi = np.random.choice([
            'DKI Jakarta', 'Jawa Barat', 'Jawa Tengah', 'Jawa Timur',
            'Banten', 'Sumatera Utara', 'Sulawesi Selatan', 'Bali',
            'Kalimantan Timur', 'Papua'
        ], self.n_samples, p=[0.25, 0.15, 0.12, 0.12, 0.10, 0.08, 0.06, 0.05, 0.04, 0.03])
        
        # Status pernikahan
        status_nikah = np.random.choice(
            ['Menikah', 'Belum Menikah', 'Cerai'],
            self.n_samples, 
            p=[0.60, 0.30, 0.10]
        )
        
        # Pendidikan
        pendidikan = np.random.choice(
            ['SMA', 'D3', 'S1', 'S2', 'S3'],
            self.n_samples,
            p=[0.35, 0.15, 0.35, 0.12, 0.03]
        )
        
        # Pekerjaan
        pekerjaan = np.random.choice([
            'Karyawan Swasta', 'PNS', 'Wiraswasta', 'BUMN', 'Profesional'
        ], self.n_samples, p=[0.45, 0.20, 0.20, 0.10, 0.05])
        
        # Penghasilan bulanan (dalam juta rupiah)
        penghasilan = np.random.lognormal(1.5, 0.7, self.n_samples) * 5
        penghasilan = np.clip(penghasilan, 3, 100)
        
        # Jumlah tanggungan
        tanggungan = np.random.poisson(1.5, self.n_samples)
        tanggungan = np.clip(tanggungan, 0, 6)
        
        # Riwayat kredit (skor 300-850)
        skor_kredit = np.random.normal(650, 80, self.n_samples)
        skor_kredit = np.clip(skor_kredit, 300, 850).astype(int)
        
        # Lama bekerja (tahun)
        lama_kerja = np.random.exponential(5, self.n_samples)
        lama_kerja = np.clip(lama_kerja, 0, 30)
        
        # Jumlah pinjaman yang diajukan (juta rupiah)
        jumlah_pinjaman = np.random.lognormal(2.5, 0.8, self.n_samples) * 10
        jumlah_pinjaman = np.clip(jumlah_pinjaman, 10, 500)
        
        # Rasio hutang terhadap penghasilan
        rasio_hutang = jumlah_pinjaman / (penghasilan * 12) * 100
        
        # Generate approval dengan bias sistemik
        approval_prob = self._calculate_biased_approval(
            gender, usia, provinsi, skor_kredit, 
            penghasilan, rasio_hutang, pekerjaan
        )
        
        approval = (np.random.random(self.n_samples) < approval_prob).astype(int)
        
        # Buat DataFrame
        df = pd.DataFrame({
            'id_aplikasi': [f'APP{str(i).zfill(6)}' for i in range(1, self.n_samples + 1)],
            'tanggal_aplikasi': [
                (datetime.now() - timedelta(days=np.random.randint(0, 365))).strftime('%Y-%m-%d')
                for _ in range(self.n_samples)
            ],
            'gender': gender,
            'usia': usia,
            'provinsi': provinsi,
            'status_nikah': status_nikah,
            'pendidikan': pendidikan,
            'pekerjaan': pekerjaan,
            'penghasilan_bulanan': penghasilan.round(2),
            'jumlah_tanggungan': tanggungan,
            'skor_kredit': skor_kredit,
            'lama_bekerja_tahun': lama_kerja.round(1),
            'jumlah_pinjaman': jumlah_pinjaman.round(2),
            'rasio_hutang_penghasilan': rasio_hutang.round(2),
            'approval': approval
        })
        
        return df
    
    def _calculate_biased_approval(self, gender, usia, provinsi, skor_kredit, 
                                   penghasilan, rasio_hutang, pekerjaan):
        """Kalkulasi probabilitas approval dengan bias sistemik"""
        
        # Base probability dari skor kredit dan rasio hutang
        base_prob = (skor_kredit - 300) / 550 * 0.7
        base_prob -= (rasio_hutang / 100) * 0.3
        base_prob = np.clip(base_prob, 0, 1)
        
        # Bias gender (wanita lebih sulit disetujui)
        gender_bias = np.where(gender == 'Wanita', -0.12, 0)
        
        # Bias usia (usia muda dan tua lebih sulit)
        age_bias = np.where((usia < 25) | (usia > 55), -0.15, 0)
        
        # Bias lokasi (luar Jawa lebih sulit)
        location_bias = np.where(
            ~np.isin(provinsi, ['DKI Jakarta', 'Jawa Barat', 'Jawa Tengah', 
                                'Jawa Timur', 'Banten', 'Bali']), 
            -0.18, 0
        )
        
        # Bias pekerjaan
        job_bias = np.where(pekerjaan == 'Wiraswasta', -0.10, 0)
        
        # Total probability dengan bias
        total_prob = base_prob + gender_bias + age_bias + location_bias + job_bias
        total_prob = np.clip(total_prob, 0, 1)
        
        return total_prob

def main():
    """Generate dan simpan dataset"""
    generator = CreditDataGenerator(n_samples=1000)
    df = generator.generate_dataset()
    
    # Simpan ke CSV
    df.to_csv('data/raw/credit_applications.csv', index=False, encoding='utf-8-sig')
    print(f"✓ Dataset berhasil dibuat: {len(df)} aplikasi kredit")
    print(f"✓ Approval rate: {df['approval'].mean()*100:.1f}%")
    print(f"✓ File disimpan: data/raw/credit_applications.csv")

if __name__ == '__main__':
    main()
