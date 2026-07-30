import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# 1. Page Configuration (Ensure sidebar defaults to expanded)
st.set_page_config(
    page_title="Student Performance Analytics Dashboard",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Sidebar Theme Settings (Radio Selector)
st.sidebar.markdown("### 🎨 Theme Settings")
theme = st.sidebar.radio(
    "Choose Theme",
    ["☀️ Light Mode", "🌙 Dark Mode"],
    index=1 # Default to Dark Mode
)
dark_mode = theme == "🌙 Dark Mode"
st.sidebar.markdown("---")

# 3. Dynamic Styling CSS Based on Sidebar Selection
if dark_mode:
    st.markdown(
        """
        <style>
        /* Enable top header container so sidebar toggle works */
        header {
            visibility: visible !important;
            background-color: transparent !important;
            border-bottom: none !important;
        }
        [data-testid="stHeader"] {
            background-color: transparent !important;
            background: transparent !important;
            display: flex !important;
        }
        
        /* Floating Action Style for Sidebar Toggle Chevron in Dark Mode */
        [data-testid="collapsedControl"] {
            background-color: #4F8BF9 !important;
            color: #FFFFFF !important;
            border-radius: 8px !important;
            padding: 4px !important;
            margin: 8px !important;
            box-shadow: 0 4px 10px rgba(0,0,0,0.3) !important;
            display: flex !important;
            visibility: visible !important;
        }
        [data-testid="collapsedControl"] * {
            color: #FFFFFF !important;
        }
        
        /* Define Streamlit theme CSS variables globally for Dark Mode */
        :root, .stApp {
            --primary-color: #4F8BF9 !important;
            --background-color: #0E1117 !important;
            --secondary-background-color: #1E293B !important;
            --text-color: #FFFFFF !important;
            
            --theme-primary-color: #4F8BF9 !important;
            --theme-background-color: #0E1117 !important;
            --theme-secondary-background-color: #1E293B !important;
            --theme-text-color: #FFFFFF !important;
        }
        
        .stApp {
            background-color: #0E1117 !important;
            color: #FFFFFF !important;
        }
        h1, h2, h3, h4, h5, h6, [data-testid="stMarkdownContainer"] p, [data-testid="stMarkdownContainer"] span {
            color: #FFFFFF !important;
        }
        section[data-testid="stSidebar"] {
            background-color: #111827 !important;
        }
        .stApp label {
            color: #FFFFFF !important;
        }
        .block-container {
            padding-top: 0.8rem !important;
            padding-bottom: 1rem !important;
        }
        
        /* Custom hover effect class for KPI cards in Dark Mode */
        .kpi-card {
            transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
        }
        .kpi-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 12px 24px rgba(0,0,0,0.4) !important;
            border-color: #4F8BF9 !important;
        }
        
        /* Style Sidebar Expanders for Dark Mode */
        [data-testid="stExpander"] {
            background-color: #1F2937 !important;
            border: 1px solid #374151 !important;
            border-radius: 12px !important;
            margin-bottom: 18px !important;
        }
        [data-testid="stExpander"] summary {
            background-color: #1F2937 !important;
            color: #FFFFFF !important;
            border-bottom: 1px solid #374151 !important;
            border-top-left-radius: 12px !important;
            border-top-right-radius: 12px !important;
        }
        [data-testid="stExpander"] summary * {
            color: #FFFFFF !important;
            font-weight: 600 !important;
        }
        
        /* Force Light Theme on Interactive Datatable Canvas wrapper in Dark Mode */
        [data-testid="stDataFrame"] {
            background-color: #FFFFFF !important;
            color: #111827 !important;
            border-radius: 10px !important;
            border: 1px solid #CBD5E1 !important;
            
            --primary-color: #2563EB !important;
            --background-color: #FFFFFF !important;
            --secondary-background-color: #F8FAFC !important;
            --text-color: #111827 !important;
            
            --theme-primary-color: #2563EB !important;
            --theme-background-color: #FFFFFF !important;
            --theme-secondary-background-color: #F8FAFC !important;
            --theme-text-color: #111827 !important;
        }
        [data-testid="stDataFrame"] * {
            background-color: transparent !important;
            color: #111827 !important;
        }
        
        /* Multiselect Styling for Dark Mode */
        .stMultiSelect [data-baseweb="select"] {
            background-color: #111827 !important;
            background: #111827 !important;
            border: 1px solid #374151 !important;
            border-radius: 10px !important;
        }
        .stMultiSelect [data-baseweb="select"] > div {
            background-color: #111827 !important;
            background: #111827 !important;
            border: none !important;
        }
        .stMultiSelect [data-baseweb="tag"] {
            background-color: #1E293B !important;
            background: #1E293B !important;
            color: #60A5FA !important;
            border: 1px solid #3B82F6 !important;
        }
        .stMultiSelect [data-baseweb="tag"] span {
            color: #60A5FA !important;
        }
        /* Search Input (Must be transparent to avoid clipping text) */
        .stMultiSelect input {
            background-color: transparent !important;
            background: transparent !important;
            color: #FFFFFF !important;
        }
        div[role="listbox"] {
            background-color: #1F2937 !important;
            color: #FFFFFF !important;
            border: 1px solid #374151 !important;
        }
        div[role="listbox"] * {
            background-color: #1F2937 !important;
            color: #FFFFFF !important;
        }
        [data-baseweb="menu"] li:hover, div[role="option"]:hover {
            background-color: #1E293B !important;
            color: #60A5FA !important;
        }
        
        /* Download Button CTA styling for Dark Mode */
        .stDownloadButton button {
            background-color: #4F8BF9 !important;
            border: 1px solid #3B82F6 !important;
            border-radius: 8px !important;
            transition: background-color 0.25s ease;
        }
        .stDownloadButton button:hover {
            background-color: #3b7ad6 !important;
        }
        .stDownloadButton button,
        .stDownloadButton button * {
            color: #FFFFFF !important;
            font-weight: 600 !important;
        }
        
        /* Force Plotly Modebar Icons visibility in Dark Mode */
        .modebar-btn svg {
            fill: #FFFFFF !important;
        }
        .modebar-btn {
            color: #FFFFFF !important;
        }
        .modebar-btn:hover svg {
            fill: #60A5FA !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    # Define custom container CSS colors for Dark Mode
    status_bg = "#1E293B"
    status_text = "#FFFFFF"
    
    kpi_bg = "#1E293B"
    kpi_card_grad = "#0F172A"
    kpi_border = "1px solid #334155"
    kpi_shadow = "0 4px 10px rgba(0,0,0,0.3)"
    
    val_color_students = "#60A5FA"
    val_color_score = "#34D399"
    val_color_attendance = "#FBBF24"
    val_color_hours = "#A78BFA"
    
    lbl_color = "#94A3B8"
    
    # Plotly Color Tokens
    chart_color = "#4F8BF9"
    paper_bg = "#0E1117"
    plot_bg = "rgba(0,0,0,0)"
    font_color = "#FFFFFF"
    grid_color = "#2E3A4E"
    marker_outline = "white"
else:
    st.markdown(
        """
        <style>
        /* Enable top header container so sidebar toggle works */
        header {
            visibility: visible !important;
            background-color: transparent !important;
            border-bottom: none !important;
        }
        [data-testid="stHeader"] {
            background-color: transparent !important;
            background: transparent !important;
            display: flex !important;
        }
        
        /* Floating Action Style for Sidebar Toggle Chevron in Light Mode */
        [data-testid="collapsedControl"] {
            background-color: #2563EB !important;
            color: #FFFFFF !important;
            border-radius: 8px !important;
            padding: 4px !important;
            margin: 8px !important;
            box-shadow: 0 4px 10px rgba(0,0,0,0.15) !important;
            display: flex !important;
            visibility: visible !important;
        }
        [data-testid="collapsedControl"] * {
            color: #FFFFFF !important;
        }
        
        /* Define Streamlit theme CSS variables globally for Light Mode */
        :root, .stApp {
            --primary-color: #2563EB !important;
            --background-color: #FFFFFF !important;
            --secondary-background-color: #FFFFFF !important;
            --text-color: #111827 !important;
            
            --theme-primary-color: #2563EB !important;
            --theme-background-color: #FFFFFF !important;
            --theme-secondary-background-color: #FFFFFF !important;
            --theme-text-color: #111827 !important;
        }
        
        .stApp {
            background-color: #F8FAFC !important;
            color: #111827 !important;
        }
        h1, h2, h3, h4, h5, h6, [data-testid="stMarkdownContainer"] p, [data-testid="stMarkdownContainer"] span {
            color: #111827 !important;
        }
        section[data-testid="stSidebar"] {
            background-color: #F1F5F9 !important; /* Softer slate sidebar */
        }
        .stApp label {
            color: #111827 !important;
        }
        .block-container {
            padding-top: 0.8rem !important;
            padding-bottom: 1rem !important;
        }
        
        /* Custom hover effect class for KPI cards in Light Mode */
        .kpi-card {
            transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
        }
        .kpi-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 12px 24px rgba(0,0,0,0.08) !important;
            border-color: #2563EB !important;
        }
        
        /* Style Sidebar Expanders for Light Mode with light gray headers */
        [data-testid="stExpander"] {
            background-color: #FFFFFF !important;
            border: 1px solid #CBD5E1 !important;
            border-radius: 12px !important;
            margin-bottom: 18px !important;
        }
        [data-testid="stExpander"] summary {
            background-color: #F8FAFC !important; /* Softer gray header background */
            color: #1E293B !important;
            border-bottom: 1px solid #CBD5E1 !important;
            border-top-left-radius: 12px !important;
            border-top-right-radius: 12px !important;
        }
        [data-testid="stExpander"] summary * {
            color: #1E293B !important;
            font-weight: 600 !important;
        }
        
        /* Force Light Theme on Interactive Datatable Canvas wrapper in Light Mode */
        [data-testid="stDataFrame"] {
            background-color: #FFFFFF !important;
            color: #111827 !important;
            border-radius: 10px !important;
            border: 1px solid #CBD5E1 !important;
            
            --primary-color: #2563EB !important;
            --background-color: #FFFFFF !important;
            --secondary-background-color: #F8FAFC !important;
            --text-color: #111827 !important;
            
            --theme-primary-color: #2563EB !important;
            --theme-background-color: #FFFFFF !important;
            --theme-secondary-background-color: #F8FAFC !important;
            --theme-text-color: #111827 !important;
        }
        [data-testid="stDataFrame"] * {
            background-color: transparent !important;
            color: #111827 !important;
        }
        
        /* Multiselect Styling for Light Mode (Standard white container, light blue chips) */
        .stMultiSelect [data-baseweb="select"] {
            background-color: #FFFFFF !important;
            background: #FFFFFF !important;
            border: 1px solid #CBD5E1 !important;
            border-radius: 10px !important;
        }
        .stMultiSelect [data-baseweb="select"] > div {
            background-color: #FFFFFF !important;
            background: #FFFFFF !important;
            border: none !important;
        }
        .stMultiSelect [data-baseweb="tag"] {
            background-color: #E8F1FF !important;
            background: #E8F1FF !important;
            color: #1D4ED8 !important;
            border: 1px solid #BFDBFE !important;
        }
        .stMultiSelect [data-baseweb="tag"] span {
            color: #1D4ED8 !important;
        }
        /* Search Input (Must be transparent to avoid clipping text) */
        .stMultiSelect input {
            background-color: transparent !important;
            background: transparent !important;
            color: #1E293B !important;
        }
        div[role="listbox"] {
            background-color: #FFFFFF !important;
            color: #1E293B !important;
            border: 1px solid #CBD5E1 !important;
        }
        div[role="listbox"] * {
            background-color: #FFFFFF !important;
            color: #1E293B !important;
        }
        [data-baseweb="menu"] li:hover, div[role="option"]:hover {
            background-color: #E8F1FF !important;
            color: #1D4ED8 !important;
        }
        
        /* Download Button CTA styling for Light Mode */
        .stDownloadButton button {
            background-color: #2563EB !important;
            border: none !important;
            border-radius: 8px !important;
            transition: background-color 0.25s ease;
        }
        .stDownloadButton button:hover {
            background-color: #1D4ED8 !important;
        }
        .stDownloadButton button,
        .stDownloadButton button * {
            color: #FFFFFF !important;
            font-weight: 600 !important;
        }
        
        /* Force Plotly Modebar Icons visibility in Light Mode */
        .modebar-btn svg {
            fill: #475569 !important;
        }
        .modebar-btn {
            color: #475569 !important;
        }
        .modebar-btn:hover svg {
            fill: #2563EB !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    # Define custom container CSS colors for Light Mode
    status_bg = "#EFF6FF"
    status_text = "#1E293B"
    
    kpi_bg = "#FFFFFF"
    kpi_card_grad = "#F8FAFC"
    kpi_border = "1px solid #E2E8F0"
    kpi_shadow = "0 4px 10px rgba(0,0,0,0.04)"
    
    val_color_students = "#1E3A8A"
    val_color_score = "#065F46"
    val_color_attendance = "#92400E"
    val_color_hours = "#5B21B6"
    
    lbl_color = "#64748B"
    
    # Plotly Color Tokens
    chart_color = "#2563EB"
    paper_bg = "#FFFFFF"
    plot_bg = "rgba(0,0,0,0)"
    font_color = "#111827"
    grid_color = "#E2E8F0"
    marker_outline = "#1E293B"

# 3.8. Global Plotly Configuration for Chart Exports
PLOTLY_CONFIG = {
    "displayModeBar": True,
    "displaylogo": False,
    "modeBarButtonsToRemove": ["lasso2d", "select2d"]
}

# 3.9. Sidebar Dataset Summary
st.sidebar.markdown(
    f"""
    <div style="background: linear-gradient(135deg, {kpi_bg} 0%, {kpi_card_grad} 100%); border: {kpi_border}; padding: 18px; border-radius: 14px; margin-bottom: 20px; box-shadow: {kpi_shadow};">
        <h4 style="margin: 0 0 12px 0; font-size: 14px; font-weight: 700; text-transform: uppercase; color: {'#4F8BF9' if dark_mode else '#2563EB'}; letter-spacing: 0.5px;">📊 Dataset Summary</h4>
        <div style="display: flex; justify-content: space-between; margin-bottom: 8px; font-size: 13px;">
            <span style="color: {lbl_color}; font-weight: 500;">Students</span>
            <strong style="color: {val_color_students}; font-family: monospace;">6,607</strong>
        </div>
        <div style="display: flex; justify-content: space-between; margin-bottom: 8px; font-size: 13px;">
            <span style="color: {lbl_color}; font-weight: 500;">Features</span>
            <strong style="color: {val_color_hours}; font-family: monospace;">20</strong>
        </div>
        <div style="display: flex; justify-content: space-between; font-size: 13px;">
            <span style="color: {lbl_color}; font-weight: 500;">Updated</span>
            <strong style="color: {val_color_score}; font-family: monospace;">Jul 2026</strong>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

def apply_theme_to_fig(fig):
    fig.update_layout(
        paper_bgcolor=paper_bg,
        plot_bgcolor=plot_bg,
        font=dict(color=font_color),
        xaxis=dict(gridcolor=grid_color, zerolinecolor=grid_color),
        yaxis=dict(gridcolor=grid_color, zerolinecolor=grid_color),
        # Style tooltips to be clean and readable on dark/light themes
        hoverlabel=dict(
            bgcolor=kpi_bg,
            font_size=13,
            font_family="sans-serif"
        ),
        # Style Plotly modebar icons (color and active hover color) directly in Python (affects iframe context)
        modebar=dict(
            bgcolor="rgba(0,0,0,0)",
            color="#A1A1AA" if dark_mode else "#475569",
            activecolor="#4F8BF9" if dark_mode else "#2563EB"
        )
    )
    fig.update_xaxes(
        showgrid=True,
        showline=True,
        linewidth=1,
        linecolor=grid_color
    )
    fig.update_yaxes(
        showgrid=True,
        showline=True,
        linewidth=1,
        linecolor=grid_color
    )
    return fig

# Centralized KPI Card Renderer to reduce code duplication
def render_kpi(title, value, accent_color, value_color, icon, badge_bg, unit=None):
    unit_html = f'<span style="font-size: 14px; color: {lbl_color}; font-weight: 600; text-transform: lowercase; margin-left: 4px;">{unit}</span>' if unit else ""
    html_content = (
        f'<div class="kpi-card" style="background: linear-gradient(135deg, {kpi_bg} 0%, {kpi_card_grad} 100%); '
        f'border: {kpi_border}; border-left: 5px solid {accent_color}; padding: 20px 18px; border-radius: 16px; '
        f'box-shadow: {kpi_shadow}; display: flex; align-items: center; justify-content: space-between;">'
        f'<div style="flex-grow: 1;">'
        f'<p style="margin: 0; color: {lbl_color}; font-size: 13px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px;">{title}</p>'
        f'<div style="margin-top: 8px; display: flex; align-items: baseline;">'
        f'<span style="color: {value_color}; font-size: 38px; font-weight: 800; line-height: 1.0;">{value}{unit_html}</span>'
        f'</div>'
        f'</div>'
        f'<div style="background-color: {badge_bg}; width: 48px; height: 48px; border-radius: 12px; '
        f'display: flex; align-items: center; justify-content: center; font-size: 24px; margin-left: 10px; '
        f'box-shadow: 0 4px 6px rgba(0,0,0,0.05);">{icon}</div>'
        f'</div>'
    )
    st.markdown(html_content, unsafe_allow_html=True)

# 4. Safe Data Loader Function
@st.cache_data
def load_data():
    try:
        data = pd.read_csv("data/StudentPerformanceFactors_Cleaned.csv")
    except FileNotFoundError:
        # Fallback to raw dataset with instant imputation
        data = pd.read_csv("data/StudentPerformanceFactors.csv")
        numerical_cols = data.select_dtypes(include=['int64', 'float64']).columns
        for col in numerical_cols:
            data[col] = data[col].fillna(data[col].median())
        categorical_cols = data.select_dtypes(include=['object', 'string']).columns
        for col in categorical_cols:
            data[col] = data[col].fillna(data[col].mode()[0])
            
    if "Student_ID" not in data.columns:
        data.insert(0, "Student_ID", [f"STU{i+1:04d}" for i in range(len(data))])
    return data

with st.spinner("Loading dashboard..."):
    df = load_data()

# 5. Sidebar Filter Panel
st.sidebar.markdown("## 🔍 Filter Panel")

# Group 1: Demographics (Expanded by default)
with st.sidebar.expander("👥 Demographics", expanded=True):
    genders = st.multiselect(
        "Select Gender", 
        options=df['Gender'].unique().tolist(), 
        default=df['Gender'].unique().tolist()
    )
    school_types = st.multiselect(
        "Select School Type", 
        options=df['School_Type'].unique().tolist(), 
        default=df['School_Type'].unique().tolist()
    )

# Group 2: Academic Factors (Collapsed by default)
with st.sidebar.expander("📚 Academic Factors", expanded=False):
    parental_involvement = st.multiselect(
        "Select Parental Involvement", 
        options=df['Parental_Involvement'].unique().tolist(), 
        default=df['Parental_Involvement'].unique().tolist()
    )
    motivation_levels = st.multiselect(
        "Select Motivation Level", 
        options=df['Motivation_Level'].unique().tolist(), 
        default=df['Motivation_Level'].unique().tolist()
    )
    teacher_quality = st.multiselect(
        "Select Teacher Quality", 
        options=df['Teacher_Quality'].unique().tolist(), 
        default=df['Teacher_Quality'].unique().tolist()
    )

# Group 3: Resources & Access (Collapsed by default)
with st.sidebar.expander("🌐 Resources & Access", expanded=False):
    internet_access = st.multiselect(
        "Select Internet Access", 
        options=df['Internet_Access'].unique().tolist(), 
        default=df['Internet_Access'].unique().tolist()
    )

# Reset Filters Button
if st.sidebar.button("🔄 Reset Filters", use_container_width=True):
    st.rerun()

# 6. Filter the Dataset
filtered_df = df[
    (df['Gender'].isin(genders)) &
    (df['School_Type'].isin(school_types)) &
    (df['Parental_Involvement'].isin(parental_involvement)) &
    (df['Motivation_Level'].isin(motivation_levels)) &
    (df['Internet_Access'].isin(internet_access)) &
    (df['Teacher_Quality'].isin(teacher_quality))
]

# 7. Executive Header Layout
st.markdown(
    """
    <h1 style='text-align:center; font-size:42px; font-weight:700; margin-bottom:5px;'>
        🎓 Student Performance Analytics
    </h1>
    <h3 style='text-align:center; color:#64748B; margin-top:0px; font-weight: 500;'>
        Executive Dashboard
    </h3>
    """,
    unsafe_allow_html=True
)

# 8. Concise Page Description (Polished layout)
st.markdown(
    f"""
    <div style="background: {status_bg}; padding: 10px 15px; border-radius: 12px; border-left: 5px solid #3B82F6; margin-bottom: 15px; color: {status_text}; font-size: 14px;">
        Analyze the key factors influencing student academic performance. Use the filters in the sidebar to explore different student groups and compare performance trends.
    </div>
    """,
    unsafe_allow_html=True
)

# 9. Main Layout with Tabs
if len(filtered_df) == 0:
    st.warning("⚠️ No records match the selected filter criteria. Please adjust your filters.")
else:
    # Initialize the 3 main tabs
    tab_dashboard, tab_visualizations, tab_database = st.tabs([
        "📊 Executive Dashboard", 
        "📈 Detailed Visualizations", 
        "📋 Student Database"
    ])
    
    # =========================================================================
    # TAB 1: EXECUTIVE SUMMARY
    # =========================================================================
    with tab_dashboard:
        st.markdown("<p style='color: #64748B; font-size: 14px; margin-top: 10px; margin-bottom: 10px;'>High-level metrics and key relationships.</p>", unsafe_allow_html=True)
        
        # Custom styled records status card
        st.markdown(
            f"""
            <div style="background: {status_bg}; padding: 10px 15px; border-radius: 14px; border-left: 5px solid #3B82F6; margin-bottom: 20px; color: {status_text}; font-size: 15px;">
                📊 Displaying <b>{len(filtered_df):,}</b> of <b>{len(df):,}</b> student records.
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Render KPI Cards using our helper function
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        with kpi_col1:
            render_kpi("Students", f"{len(filtered_df):,}", "#3B82F6", val_color_students, "👨‍🎓", "rgba(59, 130, 246, 0.15)")
        with kpi_col2:
            render_kpi("Avg Score", f"{filtered_df['Exam_Score'].mean():.1f}%", "#10B981", val_color_score, "🏆", "rgba(16, 185, 129, 0.15)")
        with kpi_col3:
            render_kpi("Attendance", f"{filtered_df['Attendance'].mean():.1f}%", "#F59E0B", val_color_attendance, "📅", "rgba(245, 158, 11, 0.15)")
        with kpi_col4:
            render_kpi("Study Hours", f"{filtered_df['Hours_Studied'].mean():.1f}", "#8B5CF6", val_color_hours, "📚", "rgba(139, 92, 246, 0.15)", unit="hrs/wk")
            
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Row 1 Charts (Histogram & Hours Studied Scatter)
        chart_row1_col1, chart_row1_col2 = st.columns(2)
        
        with chart_row1_col1:
            st.subheader("📉 Distribution of Exam Scores")
            fig_hist = px.histogram(
                filtered_df, 
                x="Exam_Score", 
                nbins=20, 
                color_discrete_sequence=[chart_color],
                labels={"Exam_Score": "Exam Score", "count": "Students"},
                marginal="box"
            )
            fig_hist.update_layout(
                bargap=0.05, 
                height=380,
                xaxis_title="Exam Score",
                yaxis_title="Number of Students",
                margin=dict(l=20, r=20, t=30, b=20)
            )
            st.plotly_chart(
                apply_theme_to_fig(fig_hist), 
                use_container_width=True,
                config=PLOTLY_CONFIG
            )
            
        with chart_row1_col2:
            st.subheader("✍️ Hours Studied vs. Exam Score")
            fig_scatter_hours = px.scatter(
                filtered_df,
                x="Hours_Studied",
                y="Exam_Score",
                color_discrete_sequence=[chart_color],
                opacity=0.6,
                trendline="ols",
                trendline_color_override="#B22222", # Softer burgundy trendline
                labels={"Hours_Studied": "Hours Studied (Weekly)", "Exam_Score": "Exam Score"}
            )
            fig_scatter_hours.update_layout(
                height=380,
                margin=dict(l=20, r=20, t=30, b=20)
            )
            fig_scatter_hours.update_traces(
                marker=dict(
                    size=7,
                    line=dict(width=0.5, color=marker_outline)
                )
            )
            st.plotly_chart(
                apply_theme_to_fig(fig_scatter_hours), 
                use_container_width=True,
                config=PLOTLY_CONFIG
            )
            
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Row 2 Charts (Parental Involvement Bar & Attendance Scatter)
        chart_row2_col1, chart_row2_col2 = st.columns(2)
        
        with chart_row2_col1:
            st.subheader("👨‍👩‍👦 Parental Involvement vs. Average Score")
            parental_df = filtered_df.groupby("Parental_Involvement")["Exam_Score"].mean().reset_index()
            parental_df["Parental_Involvement"] = pd.Categorical(
                parental_df["Parental_Involvement"], 
                categories=["Low", "Medium", "High"], 
                ordered=True
            )
            parental_df = parental_df.sort_values("Parental_Involvement")
            
            fig_bar = px.bar(
                parental_df,
                x="Parental_Involvement",
                y="Exam_Score",
                color="Parental_Involvement",
                color_discrete_sequence=px.colors.sequential.Blues_r,
                labels={"Parental_Involvement": "Parental Involvement", "Exam_Score": "Average Score (%)"},
                text_auto=".2f"
            )
            fig_bar.update_layout(
                showlegend=False, 
                yaxis_range=[60, 70], 
                height=380,
                xaxis_title="Parental Involvement",
                yaxis_title="Average Score (%)",
                margin=dict(l=20, r=20, t=30, b=20)
            )
            st.plotly_chart(
                apply_theme_to_fig(fig_bar), 
                use_container_width=True,
                config=PLOTLY_CONFIG
            )
            
        with chart_row2_col2:
            st.subheader("🏫 Attendance Rate vs. Exam Score")
            fig_scatter_att = px.scatter(
                filtered_df,
                x="Attendance",
                y="Exam_Score",
                color_discrete_sequence=["#2ECC71"],
                opacity=0.6,
                trendline="ols",
                trendline_color_override="#B22222", # Softer burgundy trendline
                labels={"Attendance": "Attendance (%)", "Exam_Score": "Exam Score"}
            )
            fig_scatter_att.update_layout(
                height=380,
                margin=dict(l=20, r=20, t=30, b=20)
            )
            fig_scatter_att.update_traces(
                marker=dict(
                    size=7,
                    line=dict(width=0.5, color=marker_outline)
                )
            )
            st.plotly_chart(
                apply_theme_to_fig(fig_scatter_att), 
                use_container_width=True,
                config=PLOTLY_CONFIG
            )
            
        # --- Dynamic Executive Insights Panel ---
        # 1. Teacher Quality Insight
        high_tq = filtered_df[filtered_df['Teacher_Quality'] == 'High']['Exam_Score'].mean()
        low_tq = filtered_df[filtered_df['Teacher_Quality'] == 'Low']['Exam_Score'].mean()
        if not pd.isna(high_tq) and not pd.isna(low_tq):
            diff_tq = high_tq - low_tq
            if diff_tq >= 0:
                tq_insight = f"Students with <b>High Teacher Quality</b> scored <b>{diff_tq:.1f}% higher</b> than those with Low Teacher Quality."
            else:
                tq_insight = f"Students with <b>High Teacher Quality</b> scored <b>{abs(diff_tq):.1f}% lower</b> than those with Low Teacher Quality."
        elif not pd.isna(high_tq):
            tq_insight = f"Students with <b>High Teacher Quality</b> averaged <b>{high_tq:.1f}%</b> (Low Teacher Quality data not available in filtered set)."
        else:
            tq_insight = "Teacher Quality performance differences could not be calculated with current filters."

        # 2. Attendance Insight
        if len(filtered_df) > 1 and filtered_df['Attendance'].nunique() > 1 and filtered_df['Exam_Score'].nunique() > 1:
            att_corr = filtered_df['Attendance'].corr(filtered_df['Exam_Score'])
            if att_corr > 0.1:
                attendance_insight = f"<b>Higher attendance</b> is positively associated with exam performance (correlation: r = {att_corr:.2f})."
            elif att_corr < -0.1:
                attendance_insight = f"<b>Higher attendance</b> is negatively associated with exam performance (correlation: r = {att_corr:.2f})."
            else:
                attendance_insight = "Attendance shows a weak correlation with exam performance in the filtered cohort."
        else:
            attendance_insight = "Attendance correlation could not be calculated with current filters."

        # 3. Internet Access Insight
        yes_internet = filtered_df[filtered_df['Internet_Access'] == 'Yes']['Exam_Score'].mean()
        no_internet = filtered_df[filtered_df['Internet_Access'] == 'No']['Exam_Score'].mean()
        if not pd.isna(yes_internet) and not pd.isna(no_internet):
            diff_net = yes_internet - no_internet
            if diff_net >= 0:
                internet_insight = f"<b>Internet Access</b> is linked to higher average scores (students with access scored <b>{diff_net:.1f}% higher</b>)."
            else:
                internet_insight = f"<b>Internet Access</b> is linked to lower average scores (students with access scored <b>{abs(diff_net):.1f}% lower</b>)."
        elif not pd.isna(yes_internet):
            internet_insight = f"Students with <b>Internet Access</b> averaged <b>{yes_internet:.1f}%</b> (data for students without access not available)."
        else:
            internet_insight = "Internet Access comparisons could not be calculated with current filters."

        st.markdown("---")
        st.markdown(
            f"""
            <div style="
                background: linear-gradient(135deg, {kpi_bg} 0%, {kpi_card_grad} 100%);
                border: {kpi_border};
                border-left: 5px solid {'#4F8BF9' if dark_mode else '#2563EB'};
                padding: 22px;
                border-radius: 16px;
                box-shadow: {kpi_shadow};
                margin-top: 15px;
            ">
                <h3 style="margin: 0 0 15px 0; font-size: 20px; font-weight: 700; color: {font_color}; display: flex; align-items: center; gap: 8px;">
                    📌 Executive Insights
                </h3>
                <ul style="margin: 0; padding-left: 20px; color: {font_color}; font-size: 14.5px; line-height: 1.8;">
                    <li><b>Average Exam Score:</b> {filtered_df['Exam_Score'].mean():.1f}%</li>
                    <li>{tq_insight}</li>
                    <li>{attendance_insight}</li>
                    <li>{internet_insight}</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True
        )
            
    # =========================================================================
    # TAB 2: EXPLORATORY VISUALIZATIONS (Learning Environment, Heatmap, Outliers)
    # =========================================================================
    with tab_visualizations:
        st.markdown("<p style='color: #64748B; font-size: 14px; margin-top: 10px; margin-bottom: 10px;'>Explore additional environmental and statistical factors affecting student performance.</p>", unsafe_allow_html=True)
        
        # Row 1: 1x3 Grid of box plots for environmental factors
        st.subheader("🏫 Learning Environment Factors")
        env_col1, env_col2, env_col3 = st.columns(3)
        
        with env_col1:
            st.markdown("<p style='text-align: center; font-weight: 600; margin-bottom: 2px;'>Teacher Quality</p>", unsafe_allow_html=True)
            
            # Group averages for Vertical Bar Chart
            tq_df = filtered_df.groupby("Teacher_Quality")["Exam_Score"].mean().reset_index()
            tq_df["Teacher_Quality"] = pd.Categorical(
                tq_df["Teacher_Quality"], 
                categories=["Low", "Medium", "High"], 
                ordered=True
            )
            tq_df = tq_df.sort_values("Teacher_Quality")
            
            fig_tq = px.bar(
                tq_df,
                x="Teacher_Quality",
                y="Exam_Score",
                color="Teacher_Quality",
                color_discrete_sequence=px.colors.sequential.Blues_r,
                text_auto=".2f",
                labels={"Teacher_Quality": "Teacher Quality", "Exam_Score": "Avg Score (%)"}
            )
            fig_tq.update_layout(
                showlegend=False, 
                yaxis_range=[60, 70], 
                height=360, 
                margin=dict(l=10, r=10, t=10, b=10)
            )
            st.plotly_chart(apply_theme_to_fig(fig_tq), use_container_width=True, config=PLOTLY_CONFIG)
            
        with env_col2:
            st.markdown("<p style='text-align: center; font-weight: 600; margin-bottom: 2px;'>Internet Access</p>", unsafe_allow_html=True)
            
            # Donut Chart for Internet Access Proportions
            ia_df = filtered_df["Internet_Access"].value_counts().reset_index()
            ia_df.columns = ["Internet_Access", "Count"]
            
            fig_ia = px.pie(
                ia_df,
                names="Internet_Access",
                values="Count",
                hole=0.45,
                color="Internet_Access",
                color_discrete_sequence=px.colors.sequential.Greens_r,
                labels={"Internet_Access": "Internet Access", "Count": "Students"}
            )
            fig_ia.update_layout(
                height=360,
                margin=dict(l=10, r=10, t=10, b=10)
            )
            st.plotly_chart(apply_theme_to_fig(fig_ia), use_container_width=True, config=PLOTLY_CONFIG)
            
        with env_col3:
            st.markdown("<p style='text-align: center; font-weight: 600; margin-bottom: 2px;'>School Type</p>", unsafe_allow_html=True)
            
            # Treemap Chart for School Type
            st_df = filtered_df.groupby("School_Type")["Exam_Score"].mean().reset_index()
            fig_st = px.treemap(
                st_df,
                path=["School_Type"],
                values="Exam_Score",
                color="Exam_Score",
                color_continuous_scale="Purples",
                labels={"School_Type": "School Type", "Exam_Score": "Avg Score (%)"}
            )
            fig_st.update_layout(
                height=360, 
                margin=dict(l=10, r=10, t=10, b=10)
            )
            st.plotly_chart(apply_theme_to_fig(fig_st), use_container_width=True, config=PLOTLY_CONFIG)
            
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Row 2: Heatmap (Left) and Outliers (Right)
        vis_row2_col1, vis_row2_col2 = st.columns(2)
        
        with vis_row2_col1:
            st.subheader("🔥 Correlation Heatmap")
            numerical_df = filtered_df.select_dtypes(include=['int64', 'float64'])
            if len(numerical_df.columns) > 1:
                correlation_matrix = numerical_df.corr()
                fig_heat = px.imshow(
                    correlation_matrix,
                    text_auto=".2f",
                    color_continuous_scale="RdBu_r",
                    range_color=[-1, 1],
                    labels=dict(color="Correlation")
                )
                fig_heat.update_layout(height=400, margin=dict(l=20, r=20, t=30, b=20))
                # Rotate x-axis labels for better layout fit
                fig_heat.update_xaxes(tickangle=-45)
                st.plotly_chart(apply_theme_to_fig(fig_heat), use_container_width=True, config=PLOTLY_CONFIG)
            else:
                st.info("Insufficient numeric columns selected to calculate a correlation matrix.")
                
        with vis_row2_col2:
            st.subheader("📦 Outlier Box Plot")
            fig_out = px.box(
                filtered_df,
                x="Exam_Score",
                color_discrete_sequence=["#E74C3C" if dark_mode else "#D0021B"],
                points="outliers",
                labels={"Exam_Score": "Exam Score"}
            )
            fig_out.update_layout(
                height=400, 
                margin=dict(l=20, r=20, t=30, b=20)
            )
            st.plotly_chart(apply_theme_to_fig(fig_out), use_container_width=True, config=PLOTLY_CONFIG)
            
    # =========================================================================
    # TAB 3: DATA EXPLORER & CSV (Interactive database grid and downloader)
    # =========================================================================
    with tab_database:
        st.markdown("<p style='color: #64748B; font-size: 14px; margin-top: 10px; margin-bottom: 10px;'>Browse and export filtered student records.</p>", unsafe_allow_html=True)
        
        # Search input for Student ID
        search_col1, search_col2 = st.columns([1.5, 2.5])
        with search_col1:
            search_query = st.text_input("🔍 Search by Student ID:", placeholder="e.g., STU0452")
            
        if search_query.strip():
            db_df = filtered_df[filtered_df['Student_ID'].str.contains(search_query.strip(), case=False, na=False)]
        else:
            db_df = filtered_df
            
        # Display record count status card inside Tab 3
        st.info(f"📋 Showing **{len(db_df):,}** of **{len(filtered_df):,}** students based on active filter and search selections.")
        
        # Main Interactive DataFrame (Fixed height at 450px)
        st.dataframe(db_df, use_container_width=True, height=450)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Download CSV Section (Grouped and stacked vertically, left-aligned at 280px width)
        st.subheader("📥 Export Selected Cohort")
        st.markdown("<p style='font-size: 14px; color: #94A3B8; margin-top: -10px; margin-bottom: 10px;'>Download the currently filtered dataset as a portable CSV file.</p>", unsafe_allow_html=True)
        
        csv_data = db_df.to_csv(index=False).encode('utf-8')
        col_dl, _ = st.columns([1, 2.5]) # Constrain download button to ~300px
        with col_dl:
            st.download_button(
                label="Download Filtered CSV",
                data=csv_data,
                file_name="filtered_student_performance_data.csv",
                mime="text/csv",
                use_container_width=True
            )

# 11. Footer Section (Always visible at the bottom of the page)
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #94A3B8; font-size: 13px; font-family: sans-serif; line-height: 1.6;'>
        🎓 <b>Student Performance Analytics Dashboard</b><br>
        <span style='font-size: 12px; opacity: 0.85;'>Dataset: <i>Student Performance Factors</i></span><br>
        <span style='font-size: 12px; opacity: 0.85;'>Built with <b>Streamlit • Plotly • Pandas</b></span><br>
        <span style='font-size: 12px; opacity: 0.85;'>Built by <b>Narappa Gari Nagesh</b> | B.Tech CSE (Data Science)</span><br>
        <div style='font-size: 11px; opacity: 0.7; margin-top: 5px;'>© 2026</div>
    </div>
    """,
    unsafe_allow_html=True
)
