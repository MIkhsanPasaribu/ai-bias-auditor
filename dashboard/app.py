"""
AI Bias Auditor - Streamlit Dashboard
Dashboard interaktif untuk audit bias AI sistem kredit
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from bias_auditor import AIBiasAuditor
from data_generator import CreditDataGenerator

# Page config
st.set_page_config(
    page_title="AI Bias Auditor",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #555;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .warning-box {
        background-color: #fff3cd;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #ffc107;
    }
    .danger-box {
        background-color: #f8d7da;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #dc3545;
    }
    .success-box {
        background-color: #d4edda;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #28a745;
    }
</style>
""", unsafe_allow_html=True)

def load_data():
    """Load atau generate data"""
    data_path = 'data/raw/credit_applications.csv'
    
    if os.path.exists(data_path):
        df = pd.read_csv(data_path)
    else:
        st.info("📊 Generating dataset simulasi...")
        generator = CreditDataGenerator(n_samples=1000)
        df = generator.generate_dataset()
        df.to_csv(data_path, index=False, encoding='utf-8-sig')
        st.success("✓ Dataset berhasil dibuat!")
    
    return df

def display_header():
    """Display header dashboard"""
    st.markdown('<p class="main-header">🔍 AI Bias Auditor 2025</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Audit Otomatis Bias AI pada Sistem Persetujuan Kredit</p>', unsafe_allow_html=True)
    st.markdown("---")

def display_overview(df, auditor):
    """Display overview metrics"""
    st.subheader("📊 Ringkasan Data")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Aplikasi", f"{len(df):,}")
    
    with col2:
        approved = df['approval'].sum()
        st.metric("Total Disetujui", f"{approved:,}")
    
    with col3:
        approval_rate = df['approval'].mean() * 100
        st.metric("Approval Rate", f"{approval_rate:.1f}%")
    
    with col4:
        avg_amount = df['jumlah_pinjaman'].mean()
        st.metric("Rata-rata Pinjaman", f"Rp {avg_amount:.1f}M")

def plot_gender_bias(hasil_gender):
    """Plot visualisasi bias gender"""
    
    data = []
    for gender, stats in hasil_gender.items():
        if gender != 'analisis':
            data.append({
                'Gender': gender,
                'Approval Rate (%)': stats['approval_rate'] * 100,
                'Total Aplikasi': stats['total_aplikasi']
            })
    
    df_plot = pd.DataFrame(data)
    
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=('Approval Rate berdasarkan Gender', 
                       'Distribusi Aplikasi berdasarkan Gender'),
        specs=[[{'type': 'bar'}, {'type': 'pie'}]]
    )
    
    # Bar chart
    fig.add_trace(
        go.Bar(
            x=df_plot['Gender'],
            y=df_plot['Approval Rate (%)'],
            marker_color=['#1f77b4', '#ff7f0e'],
            text=df_plot['Approval Rate (%)'].round(1),
            textposition='outside',
            showlegend=False
        ),
        row=1, col=1
    )
    
    # Pie chart
    fig.add_trace(
        go.Pie(
            labels=df_plot['Gender'],
            values=df_plot['Total Aplikasi'],
            marker_colors=['#1f77b4', '#ff7f0e']
        ),
        row=1, col=2
    )
    
    fig.update_layout(height=400, showlegend=True)
    fig.update_yaxes(title_text="Approval Rate (%)", row=1, col=1)
    
    return fig

def plot_age_bias(hasil_usia):
    """Plot visualisasi bias usia"""
    
    data = []
    for kategori, stats in hasil_usia.items():
        if kategori != 'analisis':
            data.append({
                'Kategori Usia': str(kategori),
                'Approval Rate (%)': stats['approval_rate'] * 100,
                'Total Aplikasi': stats['total_aplikasi']
            })
    
    df_plot = pd.DataFrame(data)
    
    # Sort by age category
    age_order = ['21-25', '26-35', '36-45', '46-55', '56+']
    df_plot['Kategori Usia'] = pd.Categorical(df_plot['Kategori Usia'], 
                                               categories=age_order, 
                                               ordered=True)
    df_plot = df_plot.sort_values('Kategori Usia')
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=df_plot['Kategori Usia'],
        y=df_plot['Approval Rate (%)'],
        marker_color='#2ca02c',
        text=df_plot['Approval Rate (%)'].round(1),
        textposition='outside',
        hovertemplate='<b>%{x}</b><br>Approval Rate: %{y:.1f}%<br>Total: %{customdata:,}<extra></extra>',
        customdata=df_plot['Total Aplikasi']
    ))
    
    fig.update_layout(
        title='Approval Rate berdasarkan Kelompok Usia',
        xaxis_title='Kategori Usia',
        yaxis_title='Approval Rate (%)',
        height=400
    )
    
    return fig

def plot_location_bias(hasil_lokasi):
    """Plot visualisasi bias lokasi"""
    
    # Data agregat
    data_agregat = []
    for kategori, stats in hasil_lokasi.items():
        if kategori not in ['analisis', 'per_provinsi']:
            data_agregat.append({
                'Kategori': kategori,
                'Approval Rate (%)': stats['approval_rate'] * 100,
                'Total Aplikasi': stats['total_aplikasi']
            })
    
    df_agregat = pd.DataFrame(data_agregat)
    
    # Data per provinsi
    data_provinsi = []
    for provinsi, stats in hasil_lokasi['per_provinsi'].items():
        data_provinsi.append({
            'Provinsi': provinsi,
            'Approval Rate (%)': stats['approval_rate'] * 100,
            'Total Aplikasi': stats['total_aplikasi']
        })
    
    df_provinsi = pd.DataFrame(data_provinsi).sort_values('Approval Rate (%)')
    
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=('Jawa & Bali vs Luar Jawa', 
                       'Approval Rate per Provinsi'),
        specs=[[{'type': 'bar'}, {'type': 'bar'}]]
    )
    
    # Chart agregat
    fig.add_trace(
        go.Bar(
            x=df_agregat['Kategori'],
            y=df_agregat['Approval Rate (%)'],
            marker_color=['#d62728', '#9467bd'],
            text=df_agregat['Approval Rate (%)'].round(1),
            textposition='outside',
            showlegend=False
        ),
        row=1, col=1
    )
    
    # Chart per provinsi
    fig.add_trace(
        go.Bar(
            x=df_provinsi['Approval Rate (%)'],
            y=df_provinsi['Provinsi'],
            orientation='h',
            marker_color='#17becf',
            text=df_provinsi['Approval Rate (%)'].round(1),
            textposition='outside',
            showlegend=False
        ),
        row=1, col=2
    )
    
    fig.update_layout(height=400)
    fig.update_yaxes(title_text="Approval Rate (%)", row=1, col=1)
    fig.update_xaxes(title_text="Approval Rate (%)", row=1, col=2)
    
    return fig

def display_bias_alert(kategori_bias, disparitas, kelompok_dirugikan):
    """Display bias alert box"""
    
    if 'Rendah' in kategori_bias:
        st.markdown(f"""
        <div class="success-box">
            <strong>✓ Status: {kategori_bias}</strong><br>
            Disparitas: {disparitas:.2f}%<br>
            Sistem menunjukkan bias minimal pada dimensi ini.
        </div>
        """, unsafe_allow_html=True)
    elif 'Sedang' in kategori_bias:
        st.markdown(f"""
        <div class="warning-box">
            <strong>⚠️ Status: {kategori_bias}</strong><br>
            Disparitas: {disparitas:.2f}%<br>
            Kelompok dirugikan: {kelompok_dirugikan}<br>
            Perlu monitoring dan evaluasi lebih lanjut.
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="danger-box">
            <strong>⛔ Status: {kategori_bias}</strong><br>
            Disparitas: {disparitas:.2f}%<br>
            Kelompok dirugikan: {kelompok_dirugikan}<br>
            Diperlukan tindakan perbaikan segera!
        </div>
        """, unsafe_allow_html=True)

def display_recommendations(hasil_audit):
    """Display rekomendasi berdasarkan hasil audit"""
    
    st.subheader("💡 Rekomendasi Tindakan")
    
    recommendations = []
    
    # Check gender bias
    gender_disparitas = hasil_audit['gender']['analisis']['disparitas_persen']
    if gender_disparitas > 10:
        recommendations.append({
            'dimensi': 'Gender',
            'prioritas': 'Tinggi',
            'rekomendasi': 'Terapkan fairness constraint pada model AI untuk memastikan equal opportunity antara gender. Lakukan re-training dengan balanced dataset.'
        })
    
    # Check age bias
    usia_disparitas = hasil_audit['usia']['analisis']['disparitas_persen']
    if usia_disparitas > 15:
        recommendations.append({
            'dimensi': 'Usia',
            'prioritas': 'Tinggi',
            'rekomendasi': 'Review kebijakan approval untuk kelompok usia tertentu. Pastikan kriteria objektif berdasarkan kelayakan kredit, bukan usia.'
        })
    
    # Check location bias
    lokasi_disparitas = hasil_audit['lokasi']['analisis']['disparitas_persen']
    if lokasi_disparitas > 15:
        recommendations.append({
            'dimensi': 'Lokasi',
            'prioritas': 'Tinggi',
            'rekomendasi': 'Ekspansi data training untuk wilayah underrepresented. Implementasi lokasi-agnostic features dalam model.'
        })
    
    if not recommendations:
        st.success("✓ Sistem menunjukkan bias minimal pada semua dimensi yang diaudit. Tetap lakukan monitoring berkala.")
    else:
        for rec in recommendations:
            st.markdown(f"""
            **{rec['dimensi']}** (Prioritas: {rec['prioritas']})  
            {rec['rekomendasi']}
            """)
            st.markdown("---")

def main():
    """Main dashboard function"""
    
    display_header()
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Pengaturan")
        
        if st.button("🔄 Generate Dataset Baru", width='stretch'):
            with st.spinner("Generating dataset..."):
                generator = CreditDataGenerator(n_samples=1000)
                df = generator.generate_dataset()
                df.to_csv('data/raw/credit_applications.csv', index=False, encoding='utf-8-sig')
                st.success("Dataset baru berhasil dibuat!")
                st.rerun()
        
        st.markdown("---")
        st.markdown("### 📖 Tentang")
        st.markdown("""
        **AI Bias Auditor** adalah tool audit otomatis untuk mendeteksi bias 
        sistemik dalam model AI persetujuan kredit.
        
        **Dimensi Audit:**
        - Gender
        - Usia
        - Lokasi Geografis
        
        **Developer:**  
        Mahasiswa Audit Sistem Informasi  
        Universitas Indonesia
        """)
    
    # Load data
    df = load_data()
    
    # Initialize auditor
    auditor = AIBiasAuditor(dataframe=df)
    
    # Display overview
    display_overview(df, auditor)
    
    st.markdown("---")
    
    # Tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🔍 Audit Gender", 
        "📅 Audit Usia", 
        "🗺️ Audit Lokasi",
        "📊 Data Eksplorasi",
        "📄 Laporan Lengkap"
    ])
    
    # Tab 1: Gender Bias
    with tab1:
        st.header("Audit Bias Gender")
        
        hasil_gender = auditor.audit_gender_bias()
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            fig = plot_gender_bias(hasil_gender)
            st.plotly_chart(fig, width='stretch')
        
        with col2:
            st.subheader("Detail Statistik")
            for gender, stats in hasil_gender.items():
                if gender != 'analisis':
                    st.markdown(f"**{gender}**")
                    st.metric("Approval Rate", f"{stats['approval_rate']*100:.2f}%")
                    st.metric("Rata-rata Skor Kredit", f"{stats['rata_skor_kredit']:.0f}")
                    st.markdown("---")
        
        st.subheader("Analisis Bias")
        display_bias_alert(
            hasil_gender['analisis']['kategori_bias'],
            hasil_gender['analisis']['disparitas_persen'],
            hasil_gender['analisis']['kelompok_dirugikan']
        )
    
    # Tab 2: Age Bias
    with tab2:
        st.header("Audit Bias Usia")
        
        hasil_usia = auditor.audit_age_bias()
        
        fig = plot_age_bias(hasil_usia)
        st.plotly_chart(fig, width='stretch')
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Kelompok Terfavorit", 
                     hasil_usia['analisis']['kelompok_terfavorit'])
        
        with col2:
            st.metric("Kelompok Dirugikan",
                     hasil_usia['analisis']['kelompok_dirugikan'])
        
        with col3:
            st.metric("Disparitas",
                     f"{hasil_usia['analisis']['disparitas_persen']:.2f}%")
        
        st.subheader("Analisis Bias")
        display_bias_alert(
            hasil_usia['analisis']['kategori_bias'],
            hasil_usia['analisis']['disparitas_persen'],
            hasil_usia['analisis']['kelompok_dirugikan']
        )
    
    # Tab 3: Location Bias
    with tab3:
        st.header("Audit Bias Lokasi")
        
        hasil_lokasi = auditor.audit_location_bias()
        
        fig = plot_location_bias(hasil_lokasi)
        st.plotly_chart(fig, width='stretch')
        
        st.subheader("Analisis Bias")
        display_bias_alert(
            hasil_lokasi['analisis']['kategori_bias'],
            hasil_lokasi['analisis']['disparitas_persen'],
            hasil_lokasi['analisis']['kelompok_dirugikan']
        )
    
    # Tab 4: Data Exploration
    with tab4:
        st.header("Eksplorasi Data")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Distribution of credit scores
            fig_skor = px.histogram(df, x='skor_kredit', nbins=30,
                                   title='Distribusi Skor Kredit',
                                   color='approval', 
                                   color_discrete_map={0: '#ff7f0e', 1: '#2ca02c'},
                                   labels={'approval': 'Status'})
            st.plotly_chart(fig_skor, width='stretch')
        
        with col2:
            # Distribution of loan amount
            fig_pinjaman = px.histogram(df, x='jumlah_pinjaman', nbins=30,
                                       title='Distribusi Jumlah Pinjaman',
                                       color='approval',
                                       color_discrete_map={0: '#ff7f0e', 1: '#2ca02c'},
                                       labels={'approval': 'Status'})
            st.plotly_chart(fig_pinjaman, width='stretch')
        
        # Sample data
        st.subheader("Sample Data (10 baris pertama)")
        st.dataframe(df.head(10), width='stretch')
        
        # Download button
        csv = df.to_csv(index=False, encoding='utf-8-sig')
        st.download_button(
            label="📥 Download Dataset Lengkap (CSV)",
            data=csv,
            file_name="credit_applications.csv",
            mime="text/csv"
        )
    
    # Tab 5: Full Report
    with tab5:
        st.header("Laporan Audit Lengkap")
        
        hasil_audit = auditor.audit_comprehensive()
        
        # Display recommendations
        display_recommendations(hasil_audit)
        
        st.markdown("---")
        
        # Generate and display text report
        report = auditor.generate_report()
        st.text(report)
        
        # Download report
        st.download_button(
            label="📥 Download Laporan (TXT)",
            data=report,
            file_name="laporan_audit_bias_ai.txt",
            mime="text/plain"
        )

if __name__ == '__main__':
    main()
