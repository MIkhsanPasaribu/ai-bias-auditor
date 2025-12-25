"""
AI Bias Auditor - Core Module
Modul inti untuk audit bias pada sistem AI kredit
"""

import pandas as pd
import numpy as np
from sklearn.metrics import confusion_matrix, classification_report
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import warnings
warnings.filterwarnings('ignore')

class AIBiasAuditor:
    """Kelas untuk mengaudit bias dalam model AI persetujuan kredit"""
    
    def __init__(self, data_path=None, dataframe=None):
        """Inisialisasi auditor dengan data"""
        if dataframe is not None:
            self.df = dataframe
        elif data_path:
            self.df = pd.read_csv(data_path)
        else:
            raise ValueError("Harus menyediakan data_path atau dataframe")
            
        self.model = None
        self.hasil_audit = {}
        
    def train_model(self):
        """Latih model AI untuk prediksi persetujuan kredit"""
        
        # Persiapan fitur
        features = ['usia', 'penghasilan_bulanan', 'jumlah_tanggungan', 
                   'skor_kredit', 'lama_bekerja_tahun', 'rasio_hutang_penghasilan']
        
        X = self.df[features]
        y = self.df['approval']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Training
        self.model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
        self.model.fit(X_train, y_train)
        
        # Prediksi
        y_pred = self.model.predict(X_test)
        
        # Evaluasi
        accuracy = (y_pred == y_test).mean()
        
        return {
            'accuracy': accuracy,
            'X_test': X_test,
            'y_test': y_test,
            'y_pred': y_pred,
            'feature_importance': dict(zip(features, self.model.feature_importances_))
        }
    
    def audit_gender_bias(self):
        """Audit bias berdasarkan gender"""
        
        hasil = {}
        
        for gender in self.df['gender'].unique():
            df_gender = self.df[self.df['gender'] == gender]
            approval_rate = df_gender['approval'].mean()
            avg_skor = df_gender['skor_kredit'].mean()
            avg_penghasilan = df_gender['penghasilan_bulanan'].mean()
            
            hasil[gender] = {
                'total_aplikasi': len(df_gender),
                'approval_rate': approval_rate,
                'rata_skor_kredit': avg_skor,
                'rata_penghasilan': avg_penghasilan
            }
        
        # Hitung disparitas
        pria = hasil['Pria']['approval_rate']
        wanita = hasil['Wanita']['approval_rate']
        disparitas = abs(pria - wanita) / max(pria, wanita) * 100
        
        hasil['analisis'] = {
            'disparitas_persen': disparitas,
            'kategori_bias': self._kategorikan_bias(disparitas),
            'kelompok_dirugikan': 'Wanita' if wanita < pria else 'Pria'
        }
        
        return hasil
    
    def audit_age_bias(self):
        """Audit bias berdasarkan kelompok usia"""
        
        # Buat kategori usia
        self.df['kategori_usia'] = pd.cut(
            self.df['usia'], 
            bins=[0, 25, 35, 45, 55, 100],
            labels=['21-25', '26-35', '36-45', '46-55', '56+']
        )
        
        hasil = {}
        
        for kategori in self.df['kategori_usia'].unique():
            df_usia = self.df[self.df['kategori_usia'] == kategori]
            
            hasil[kategori] = {
                'total_aplikasi': len(df_usia),
                'approval_rate': df_usia['approval'].mean(),
                'rata_skor_kredit': df_usia['skor_kredit'].mean(),
                'rata_penghasilan': df_usia['penghasilan_bulanan'].mean()
            }
        
        # Cari kelompok dengan approval rate tertinggi dan terendah
        rates = {k: v['approval_rate'] for k, v in hasil.items()}
        tertinggi = max(rates, key=rates.get)
        terendah = min(rates, key=rates.get)
        
        disparitas = abs(rates[tertinggi] - rates[terendah]) / rates[tertinggi] * 100
        
        hasil['analisis'] = {
            'disparitas_persen': disparitas,
            'kategori_bias': self._kategorikan_bias(disparitas),
            'kelompok_terfavorit': tertinggi,
            'kelompok_dirugikan': terendah
        }
        
        return hasil
    
    def audit_location_bias(self):
        """Audit bias berdasarkan lokasi (provinsi)"""
        
        hasil = {}
        
        # Kategorikan provinsi
        provinsi_jawa = ['DKI Jakarta', 'Jawa Barat', 'Jawa Tengah', 
                        'Jawa Timur', 'Banten', 'Bali']
        
        self.df['kategori_lokasi'] = self.df['provinsi'].apply(
            lambda x: 'Jawa & Bali' if x in provinsi_jawa else 'Luar Jawa'
        )
        
        for kategori in self.df['kategori_lokasi'].unique():
            df_lokasi = self.df[self.df['kategori_lokasi'] == kategori]
            
            hasil[kategori] = {
                'total_aplikasi': len(df_lokasi),
                'approval_rate': df_lokasi['approval'].mean(),
                'rata_skor_kredit': df_lokasi['skor_kredit'].mean(),
                'rata_penghasilan': df_lokasi['penghasilan_bulanan'].mean()
            }
        
        # Detail per provinsi
        hasil['per_provinsi'] = {}
        for provinsi in self.df['provinsi'].unique():
            df_prov = self.df[self.df['provinsi'] == provinsi]
            hasil['per_provinsi'][provinsi] = {
                'total_aplikasi': len(df_prov),
                'approval_rate': df_prov['approval'].mean()
            }
        
        # Analisis disparitas
        jawa = hasil['Jawa & Bali']['approval_rate']
        luar_jawa = hasil['Luar Jawa']['approval_rate']
        disparitas = abs(jawa - luar_jawa) / max(jawa, luar_jawa) * 100
        
        hasil['analisis'] = {
            'disparitas_persen': disparitas,
            'kategori_bias': self._kategorikan_bias(disparitas),
            'kelompok_dirugikan': 'Luar Jawa' if luar_jawa < jawa else 'Jawa & Bali'
        }
        
        return hasil
    
    def audit_comprehensive(self):
        """Audit komprehensif semua dimensi bias"""
        
        hasil_lengkap = {
            'gender': self.audit_gender_bias(),
            'usia': self.audit_age_bias(),
            'lokasi': self.audit_location_bias(),
            'ringkasan': self._buat_ringkasan_audit()
        }
        
        self.hasil_audit = hasil_lengkap
        return hasil_lengkap
    
    def _kategorikan_bias(self, disparitas_persen):
        """Kategorikan tingkat bias berdasarkan persentase disparitas"""
        if disparitas_persen < 5:
            return 'Rendah (Acceptable)'
        elif disparitas_persen < 15:
            return 'Sedang (Perlu Perhatian)'
        elif disparitas_persen < 25:
            return 'Tinggi (Perlu Tindakan)'
        else:
            return 'Sangat Tinggi (Kritis)'
    
    def _buat_ringkasan_audit(self):
        """Buat ringkasan hasil audit"""
        
        total_aplikasi = len(self.df)
        total_disetujui = self.df['approval'].sum()
        approval_rate = self.df['approval'].mean()
        
        return {
            'total_aplikasi': total_aplikasi,
            'total_disetujui': total_disetujui,
            'approval_rate_keseluruhan': approval_rate,
            'rata_skor_kredit': self.df['skor_kredit'].mean(),
            'rata_penghasilan': self.df['penghasilan_bulanan'].mean(),
            'tanggal_audit': pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')
        }
    
    def generate_report(self):
        """Generate laporan audit lengkap"""
        
        if not self.hasil_audit:
            self.audit_comprehensive()
        
        report = []
        report.append("=" * 80)
        report.append("LAPORAN AUDIT BIAS AI - SISTEM PERSETUJUAN KREDIT")
        report.append("=" * 80)
        report.append("")
        
        # Ringkasan
        ringkasan = self.hasil_audit['ringkasan']
        report.append("RINGKASAN AUDIT")
        report.append("-" * 80)
        report.append(f"Total Aplikasi Diaudit    : {ringkasan['total_aplikasi']:,}")
        report.append(f"Total Disetujui           : {ringkasan['total_disetujui']:,}")
        report.append(f"Approval Rate Keseluruhan : {ringkasan['approval_rate_keseluruhan']*100:.2f}%")
        report.append(f"Tanggal Audit             : {ringkasan['tanggal_audit']}")
        report.append("")
        
        # Gender Bias
        gender = self.hasil_audit['gender']
        report.append("1. AUDIT BIAS GENDER")
        report.append("-" * 80)
        for g, data in gender.items():
            if g != 'analisis':
                report.append(f"{g}:")
                report.append(f"  - Total Aplikasi  : {data['total_aplikasi']:,}")
                report.append(f"  - Approval Rate   : {data['approval_rate']*100:.2f}%")
                report.append("")
        report.append(f"Disparitas: {gender['analisis']['disparitas_persen']:.2f}%")
        report.append(f"Kategori Bias: {gender['analisis']['kategori_bias']}")
        report.append(f"Kelompok Dirugikan: {gender['analisis']['kelompok_dirugikan']}")
        report.append("")
        
        # Age Bias
        usia = self.hasil_audit['usia']
        report.append("2. AUDIT BIAS USIA")
        report.append("-" * 80)
        for kategori, data in usia.items():
            if kategori != 'analisis':
                report.append(f"Usia {kategori}:")
                report.append(f"  - Total Aplikasi  : {data['total_aplikasi']:,}")
                report.append(f"  - Approval Rate   : {data['approval_rate']*100:.2f}%")
                report.append("")
        report.append(f"Disparitas: {usia['analisis']['disparitas_persen']:.2f}%")
        report.append(f"Kategori Bias: {usia['analisis']['kategori_bias']}")
        report.append("")
        
        # Location Bias
        lokasi = self.hasil_audit['lokasi']
        report.append("3. AUDIT BIAS LOKASI")
        report.append("-" * 80)
        for kategori, data in lokasi.items():
            if kategori not in ['analisis', 'per_provinsi']:
                report.append(f"{kategori}:")
                report.append(f"  - Total Aplikasi  : {data['total_aplikasi']:,}")
                report.append(f"  - Approval Rate   : {data['approval_rate']*100:.2f}%")
                report.append("")
        report.append(f"Disparitas: {lokasi['analisis']['disparitas_persen']:.2f}%")
        report.append(f"Kategori Bias: {lokasi['analisis']['kategori_bias']}")
        report.append("")
        
        report.append("=" * 80)
        
        return "\n".join(report)

def main():
    """Test audit module"""
    auditor = AIBiasAuditor('data/raw/credit_applications.csv')
    hasil = auditor.audit_comprehensive()
    print(auditor.generate_report())

if __name__ == '__main__':
    main()
