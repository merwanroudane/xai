# -*- coding: utf-8 -*-
"""
Page 4: Vector SHAP & WindowSHAP - Temporal Adaptations
التكيفات الزمنية
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import pandas as pd

st.set_page_config(
    page_title="Vector & Window SHAP | التكيفات الزمنية",
    page_icon="🔢",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700&family=Poppins:wght@300;400;500;600;700&display=swap');
    
    .page-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 16px;
        margin-bottom: 2rem;
        color: white;
        text-align: center;
    }
    
    .info-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 8px 30px rgba(0,0,0,0.08);
        margin: 1rem 0;
        border-left: 4px solid;
    }
    
    .card-purple { border-color: #667eea; background: linear-gradient(135deg, #fff 0%, #f3e8ff 100%); }
    .card-blue { border-color: #4facfe; background: linear-gradient(135deg, #fff 0%, #e8f4fd 100%); }
    .card-pink { border-color: #f093fb; background: linear-gradient(135deg, #fff 0%, #ffeef8 100%); }
    .card-mint { border-color: #00f2fe; background: linear-gradient(135deg, #fff 0%, #e8fff4 100%); }
    .card-peach { border-color: #f5576c; background: linear-gradient(135deg, #fff 0%, #fff5e8 100%); }
    
    .formula-box {
        background: linear-gradient(135deg, #f8f9ff 0%, #e8f4fd 100%);
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        border: 2px solid #667eea;
    }
    
    .term-box {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.4rem 1rem;
        border-radius: 20px;
        font-weight: 600;
        margin: 0.2rem;
        font-size: 0.9rem;
    }
    
    .arabic-term {
        font-family: 'Tajawal', sans-serif;
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    }
    
    .problem-box {
        background: linear-gradient(135deg, #fff5e8 0%, #ffeef8 100%);
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        border-left: 5px solid #f5576c;
    }
    
    .solution-box {
        background: linear-gradient(135deg, #e8fff4 0%, #e8f4fd 100%);
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        border-left: 5px solid #00f2fe;
    }
</style>
""", unsafe_allow_html=True)

# Page Header
st.markdown("""
<div class="page-header">
    <h1>🔢 Vector SHAP & WindowSHAP</h1>
    <h2>التكيفات المتجهية والزمنية</h2>
    <p>التغلب على لعنة الأبعاد في السلاسل الزمنية | Overcoming the Curse of Dimensionality</p>
</div>
""", unsafe_allow_html=True)

# The Problem
st.markdown("## ❗ المشكلة | The Problem")

st.markdown("""
<div class="problem-box">
    <h4>🚨 لعنة الأبعاد في السلاسل الزمنية | Curse of Dimensionality in Time Series</h4>
    <p style="font-size: 1.1rem; line-height: 1.8;">
    التطبيق القياسي لـ SHAP و LIME على السلاسل الزمنية الاقتصادية غالباً <strong>يتجاهل التبعية التسلسلية</strong> 
    للملاحظات. في نماذج القياس الاقتصادي والتعلم الآلي (مثل VAR أو LSTM)، غالباً ما يتكون متجه الإدخال 
    من <strong>فترات تأخير متعددة</strong> لعدة متغيرات.
    </p>
</div>
""", unsafe_allow_html=True)

# Example of lag structure
st.markdown("### 📊 مثال: هيكل الفترات المتأخرة | Example: Lag Structure")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="info-card card-purple">
        <h4>المتغيرات | Variables</h4>
        <ul>
            <li>GDP: الناتج المحلي الإجمالي</li>
            <li>Interest Rate: معدل الفائدة</li>
            <li>Inflation: التضخم</li>
        </ul>
        <h4>الفترات المتأخرة | Lags</h4>
        <p>t-1, t-2, ..., t-12 (12 شهراً)</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card card-pink">
        <h4>إجمالي الميزات | Total Features</h4>
        <p style="font-size: 2rem; text-align: center;">
        <strong>3 × 12 = 36 ميزة</strong>
        </p>
        <h4>عدد التحالفات | Number of Coalitions</h4>
        <p style="font-size: 1.5rem; text-align: center; color: #c53030;">
        <strong>2³⁶ ≈ 69 مليار!</strong>
        </p>
    </div>
    """, unsafe_allow_html=True)

# Two Critical Problems
st.markdown("### ⚠️ مشكلتان حرجتان | Two Critical Problems")

problems_col = st.columns(2)

with problems_col[0]:
    st.markdown("""
    <div class="info-card card-peach">
        <h4>1️⃣ الانفجار الحسابي الأسي</h4>
        <h4>Exponential Computational Explosion</h4>
        <hr>
        <p>
        معاملة كل فترة متأخرة كـ "لاعب" مستقل في لعبة شابلي تؤدي إلى 
        <strong>انفجار حسابي أسي</strong> غير قابل للمعالجة.
        </p>
    </div>
    """, unsafe_allow_html=True)

with problems_col[1]:
    st.markdown("""
    <div class="info-card card-purple">
        <h4>2️⃣ تجزئة التفسير الاقتصادي</h4>
        <h4>Fragmentation of Economic Explanation</h4>
        <hr>
        <p>
        الحصول على أهمية منفصلة لكل فترة متأخرة يُفتت الرؤية الاقتصادية بدلاً من 
        <strong>تقديم صورة شاملة</strong> للمتغير.
        </p>
    </div>
    """, unsafe_allow_html=True)

# Vector SHAP Section
st.markdown("---")
st.markdown("## 🔷 Vector SHAP")
st.markdown("### SHAP المتجهي")

st.markdown("""
<div class="solution-box">
    <h4>💡 الفكرة الأساسية | Core Idea</h4>
    <p style="font-size: 1.1rem; line-height: 1.8;">
    غالباً ما يكون <strong>أكثر معنى اقتصادياً</strong> معرفة المساهمة الإجمالية لـ "معدلات الفائدة" 
    (متجه جميع فتراتها المتأخرة) بدلاً من المساهمة الفردية لـ "معدل الفائدة في t-5".
    </p>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="info-card card-blue">
        <h3>SHAP القياسي | Standard SHAP</h3>
        <span class="term-box arabic-term">تبديل الفترات الفردية</span>
        <hr>
        <p>يُبدّل كل فترة متأخرة بشكل مستقل:</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.latex(r'''
    \text{Permute: } x_{t-1}, x_{t-2}, x_{t-3}, ... \text{ independently}
    ''')

with col2:
    st.markdown("""
    <div class="info-card card-mint">
        <h3>Vector SHAP</h3>
        <span class="term-box">تبديل متجهات الفترات</span>
        <hr>
        <p>يُبدّل المتجه الكامل للمتغير:</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.latex(r'''
    \text{Permute: } \mathbf{x}_{t-k:t} = [x_{t-k}, x_{t-k+1}, ..., x_t]
    ''')

# Vector SHAP Formula
st.markdown("### 📐 خصائص Vector SHAP | Vector SHAP Properties")

st.markdown("""
<div class="formula-box">
    <h4>Vector SHAP يُرضي الخصائص المتجهية التالية:</h4>
</div>
""", unsafe_allow_html=True)

props_col = st.columns(3)

with props_col[0]:
    st.markdown("""
    <div class="info-card card-purple" style="text-align: center;">
        <h4>Vector Local Accuracy</h4>
        <h4>الدقة المحلية المتجهية</h4>
    </div>
    """, unsafe_allow_html=True)
    st.latex(r'\sum_{j=1}^{p} \phi_j^{vec} = f(\mathbf{x}) - E[f(\mathbf{X})]')

with props_col[1]:
    st.markdown("""
    <div class="info-card card-mint" style="text-align: center;">
        <h4>Vector Missingness</h4>
        <h4>الغياب المتجهي</h4>
    </div>
    """, unsafe_allow_html=True)

with props_col[2]:
    st.markdown("""
    <div class="info-card card-pink" style="text-align: center;">
        <h4>Vector Consistency</h4>
        <h4>الاتساق المتجهي</h4>
    </div>
    """, unsafe_allow_html=True)

# Visualization: Standard vs Vector SHAP
st.markdown("### 📊 مقارنة بصرية | Visual Comparison")

variables = ['GDP\nالناتج المحلي', 'Interest Rate\nمعدل الفائدة', 'Inflation\nالتضخم']
lags = ['t-1', 't-2', 't-3', 't-4', 't-5', 't-6']

# Standard SHAP values (per lag)
np.random.seed(42)
standard_values = np.random.randn(len(variables), len(lags)) * 0.5

# Vector SHAP values (per variable)
vector_values = standard_values.sum(axis=1) + np.random.randn(len(variables)) * 0.2

fig_comparison = go.Figure()

# Create subplots effect using columns
col1, col2 = st.columns(2)

with col1:
    st.markdown("#### SHAP القياسي | Standard SHAP")
    
    fig_standard = go.Figure()
    
    for i, var in enumerate(variables):
        fig_standard.add_trace(go.Bar(
            name=var,
            x=lags,
            y=standard_values[i],
            marker_color=['#4facfe', '#667eea', '#f093fb'][i]
        ))
    
    fig_standard.update_layout(
        barmode='group',
        xaxis_title="الفترات المتأخرة | Lags",
        yaxis_title="قيمة SHAP | SHAP Value",
        height=350,
        paper_bgcolor='rgba(248, 249, 255, 1)',
        plot_bgcolor='rgba(248, 249, 255, 1)'
    )
    
    st.plotly_chart(fig_standard, use_container_width=True)
    
    st.markdown("""
    <p style="text-align: center; color: #c53030;">
    ❌ <strong>18 قيمة</strong> للتفسير (3 متغيرات × 6 فترات)
    </p>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("#### Vector SHAP")
    
    fig_vector = go.Figure()
    
    colors = ['#4facfe' if v > 0 else '#f5576c' for v in vector_values]
    
    fig_vector.add_trace(go.Bar(
        x=variables,
        y=vector_values,
        marker_color=['#4facfe', '#667eea', '#f093fb'],
        text=[f"{v:.2f}" for v in vector_values],
        textposition='outside'
    ))
    
    fig_vector.update_layout(
        xaxis_title="المتغيرات | Variables",
        yaxis_title="قيمة SHAP المتجهية | Vector SHAP Value",
        height=350,
        paper_bgcolor='rgba(248, 249, 255, 1)',
        plot_bgcolor='rgba(248, 249, 255, 1)'
    )
    
    st.plotly_chart(fig_vector, use_container_width=True)
    
    st.markdown("""
    <p style="text-align: center; color: #276749;">
    ✅ <strong>3 قيم فقط</strong> للتفسير (قيمة واحدة لكل متغير)
    </p>
    """, unsafe_allow_html=True)

# WindowSHAP Section
st.markdown("---")
st.markdown("## 🪟 WindowSHAP")
st.markdown("### SHAP النوافذ الزمنية")

st.markdown("""
<div class="solution-box">
    <h4>💡 الفكرة الأساسية | Core Idea</h4>
    <p style="font-size: 1.1rem; line-height: 1.8;">
    WindowSHAP يعالج مشكلة التبعية من خلال التركيز على <strong>البعد الزمني</strong>. يُقسّم التسلسل إلى 
    <strong>نوافذ زمنية</strong> (مثل أيام أو أسابيع متتالية) ويعامل كل نافذة كميزة موحدة.
    </p>
</div>
""", unsafe_allow_html=True)

# WindowSHAP visualization
st.markdown("### 📊 تقسيم النوافذ الزمنية | Time Window Partitioning")

# Create time series with windows
time_points = np.arange(30)
values = np.sin(time_points / 5) + np.random.randn(30) * 0.3

fig_windows = go.Figure()

# Full time series
fig_windows.add_trace(go.Scatter(
    x=time_points, y=values,
    mode='lines+markers',
    line=dict(color='#667eea', width=2),
    marker=dict(size=6),
    name='Time Series\nالسلسلة الزمنية'
))

# Windows
window_colors = ['rgba(79, 172, 254, 0.3)', 'rgba(240, 147, 251, 0.3)', 
                 'rgba(0, 242, 254, 0.3)', 'rgba(245, 87, 108, 0.3)',
                 'rgba(102, 126, 234, 0.3)']
window_size = 6

for i in range(5):
    start = i * window_size
    end = start + window_size
    fig_windows.add_vrect(
        x0=start - 0.5, x1=end - 0.5,
        fillcolor=window_colors[i],
        line_width=2,
        line_color=window_colors[i].replace('0.3', '1'),
        annotation_text=f"W{i+1}",
        annotation_position="top"
    )

fig_windows.update_layout(
    title="WindowSHAP: تقسيم السلسلة الزمنية إلى نوافذ | Time Series Window Partitioning",
    xaxis_title="الزمن | Time",
    yaxis_title="القيمة | Value",
    height=400,
    paper_bgcolor='rgba(248, 249, 255, 1)',
    plot_bgcolor='rgba(248, 249, 255, 1)'
)

st.plotly_chart(fig_windows, use_container_width=True)

# Dynamic WindowSHAP
st.markdown("### 🔄 Dynamic WindowSHAP")

st.markdown("""
<div class="info-card card-mint">
    <h4>الإصدارات المتقدمة | Advanced Versions</h4>
    <p>
    <strong>Dynamic WindowSHAP</strong> يُحجّم النوافذ بشكل تكيفي بناءً على أهمية الميزات، مُجمّعاً الخطوات 
    الزمنية غير المعلوماتية لتوفير الموارد الحسابية مع الحفاظ على دقة عالية للأحداث الحرجة.
    </p>
</div>
""", unsafe_allow_html=True)

# Application Example
st.markdown("### 💼 مثال تطبيقي: التنبؤ بالتخلف السيادي")
st.markdown("### Application: Sovereign Default Prediction")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="info-card card-purple">
        <h4>🔍 السؤال التحليلي</h4>
        <p>
        عند التنبؤ بالتخلف السيادي، يمكن لـ WindowSHAP تحديد:
        </p>
        <ul>
            <li>هل يتفاعل النموذج مع <strong>تدهور تدريجي</strong> على مدى العام الماضي؟ (أهمية النافذة الطويلة)</li>
            <li>أم مع <strong>صدمة مفاجئة</strong> في الأسبوع الأخير؟ (أهمية النافذة القصيرة)</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card card-pink">
        <h4>📊 الفائدة</h4>
        <p>
        هذا يوفر للمحللين <strong>سرداً زمنياً واضحاً</strong> يساعد في فهم ديناميكيات المخاطر 
        وتحديد ما إذا كانت الأزمة نتيجة تراكم طويل المدى أو حدث مفاجئ.
        </p>
    </div>
    """, unsafe_allow_html=True)

# Window importance visualization
windows = ['أسبوع 1\nWeek 1', 'أسبوع 2\nWeek 2', 'أسبوع 3\nWeek 3', 
           'أسبوع 4\nWeek 4', 'الأسبوع الأخير\nLast Week']
window_importance = [0.05, 0.08, 0.12, 0.25, 0.50]

fig_window_imp = go.Figure()

fig_window_imp.add_trace(go.Bar(
    x=windows,
    y=window_importance,
    marker=dict(
        color=window_importance,
        colorscale='RdYlGn_r',
        showscale=True,
        colorbar=dict(title="الأهمية")
    ),
    text=[f"{v:.0%}" for v in window_importance],
    textposition='outside'
))

fig_window_imp.update_layout(
    title="أهمية النوافذ الزمنية في التنبؤ بالتخلف | Window Importance for Default Prediction",
    xaxis_title="النافذة الزمنية | Time Window",
    yaxis_title="الأهمية | Importance",
    height=400,
    paper_bgcolor='rgba(248, 249, 255, 1)',
    plot_bgcolor='rgba(248, 249, 255, 1)'
)

st.plotly_chart(fig_window_imp, use_container_width=True)

# Comparison Table
st.markdown("---")
st.markdown("## 📋 ملخص المقارنة | Comparison Summary")

comparison_data = {
    'الخاصية | Property': ['وحدة التحليل | Analysis Unit', 'تقليل الأبعاد | Dimensionality', 
                           'الحفاظ على التبعية | Dependency Preservation', 
                           'السرعة الحسابية | Computational Speed', 'الاستخدام الأمثل | Best Use'],
    'Standard SHAP': ['فترات متأخرة فردية', 'لا', '❌', 'بطيء جداً', 'بيانات مستقلة'],
    'Vector SHAP': ['متجهات المتغيرات', '✅ كبير', '✅', 'سريع', 'نماذج VAR/LSTM'],
    'WindowSHAP': ['نوافذ زمنية', '✅ متوسط', '✅', 'متوسط', 'كشف الأنظمة والأزمات']
}

df_comp = pd.DataFrame(comparison_data)

fig_table = go.Figure(data=[go.Table(
    header=dict(
        values=['<b>الخاصية | Property</b>', '<b>Standard SHAP</b>', '<b>Vector SHAP</b>', '<b>WindowSHAP</b>'],
        fill_color='#667eea',
        font=dict(color='white', size=13),
        align='center',
        height=40
    ),
    cells=dict(
        values=[df_comp['الخاصية | Property'], df_comp['Standard SHAP'], 
                df_comp['Vector SHAP'], df_comp['WindowSHAP']],
        fill_color=[['#ffeef8', '#e8f4fd', '#f3e8ff', '#fff5e8', '#e8fff4']],
        font=dict(size=12),
        align='center',
        height=35
    )
)])

fig_table.update_layout(height=300)
st.plotly_chart(fig_table, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
            border-radius: 12px; color: white;">
    <p>📖 إعداد: الدكتور مروان رودان | Dr. Merwan Roudan</p>
</div>
""", unsafe_allow_html=True)
