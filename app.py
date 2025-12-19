# -*- coding: utf-8 -*-
"""
🧠 الدليل الشامل للذكاء الاصطناعي القابل للتفسير في الاقتصاد
Comprehensive Guide to Explainable AI in Economics
إعداد: الدكتور مروان رودان | Dr. Merwan Roudan
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="XAI in Economics | الذكاء الاصطناعي القابل للتفسير",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful pastel design
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700&family=Poppins:wght@300;400;500;600;700&display=swap');
    
    :root {
        --primary-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        --secondary-gradient: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        --accent-gradient: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        --soft-pink: #ffeef8;
        --soft-blue: #e8f4fd;
        --soft-purple: #f3e8ff;
        --soft-mint: #e8fff4;
        --soft-peach: #fff5e8;
        --text-dark: #2d3748;
        --text-light: #718096;
    }
    
    .stApp {
        background: linear-gradient(180deg, #fdfbfb 0%, #ebedee 100%);
    }
    
    .main-header {
        background: var(--primary-gradient);
        padding: 3rem 2rem;
        border-radius: 20px;
        margin-bottom: 2rem;
        box-shadow: 0 20px 60px rgba(102, 126, 234, 0.3);
        text-align: center;
        color: white;
    }
    
    .main-header h1 {
        font-family: 'Tajawal', 'Poppins', sans-serif;
        font-size: 2.8rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    
    .main-header p {
        font-family: 'Poppins', sans-serif;
        font-size: 1.2rem;
        opacity: 0.95;
    }
    
    .info-card {
        background: white;
        padding: 2rem;
        border-radius: 16px;
        box-shadow: 0 10px 40px rgba(0,0,0,0.08);
        margin: 1rem 0;
        border-left: 5px solid;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .info-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 60px rgba(0,0,0,0.12);
    }
    
    .card-pink { border-color: #f093fb; background: linear-gradient(135deg, #fff 0%, var(--soft-pink) 100%); }
    .card-blue { border-color: #4facfe; background: linear-gradient(135deg, #fff 0%, var(--soft-blue) 100%); }
    .card-purple { border-color: #667eea; background: linear-gradient(135deg, #fff 0%, var(--soft-purple) 100%); }
    .card-mint { border-color: #00f2fe; background: linear-gradient(135deg, #fff 0%, var(--soft-mint) 100%); }
    .card-peach { border-color: #f5576c; background: linear-gradient(135deg, #fff 0%, var(--soft-peach) 100%); }
    
    .term-box {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 25px;
        font-weight: 600;
        margin: 0.25rem;
        font-size: 0.9rem;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .arabic-term {
        font-family: 'Tajawal', sans-serif;
        direction: rtl;
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    }
    
    .formula-box {
        background: linear-gradient(135deg, #f8f9ff 0%, #e8f4fd 100%);
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        border: 2px solid #667eea;
        box-shadow: 0 8px 30px rgba(102, 126, 234, 0.15);
    }
    
    .highlight-box {
        background: linear-gradient(135deg, #ffeef8 0%, #f3e8ff 100%);
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        border-left: 4px solid #f093fb;
    }
    
    .method-badge {
        display: inline-block;
        padding: 0.4rem 1rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin: 0.2rem;
    }
    
    .badge-propagation { background: #e8f4fd; color: #2b6cb0; }
    .badge-perturbation { background: #ffeef8; color: #b83280; }
    .badge-causal { background: #e8fff4; color: #276749; }
    .badge-attention { background: #fff5e8; color: #c05621; }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #f8f9ff 0%, #e8f4fd 100%);
    }
    
    h1, h2, h3, h4 {
        font-family: 'Tajawal', 'Poppins', sans-serif;
        color: var(--text-dark);
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: white;
        padding: 0.5rem;
        border-radius: 12px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: #f8f9ff;
        border-radius: 8px;
        color: var(--text-dark);
        font-weight: 500;
    }
    
    .stTabs [aria-selected="true"] {
        background: var(--primary-gradient);
        color: white;
    }
    
    div[data-testid="stExpander"] {
        background: white;
        border-radius: 12px;
        border: none;
        box-shadow: 0 4px 20px rgba(0,0,0,0.06);
    }
    
    .author-badge {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem 2rem;
        border-radius: 30px;
        text-align: center;
        font-family: 'Tajawal', sans-serif;
        font-size: 1.1rem;
        font-weight: 600;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
        margin: 2rem auto;
        display: inline-block;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; padding: 1rem;">
        <h2 style="color: #667eea;">🧠 XAI Economics</h2>
        <p style="color: #718096; font-size: 0.9rem;">دليل شامل للذكاء الاصطناعي القابل للتفسير</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
    ### 📚 أقسام الدليل | Guide Sections
    
    استخدم القائمة الجانبية للتنقل بين الصفحات المختلفة للدليل.
    
    Use the sidebar navigation to explore different sections of this comprehensive guide.
    """)
    
    st.markdown("---")
    
    st.markdown("""
    <div class="author-badge">
        📖 إعداد: د. مروان رودان<br>
        <small>Dr. Merwan Roudan</small>
    </div>
    """, unsafe_allow_html=True)

# Main Header
st.markdown("""
<div class="main-header">
    <h1>🧠 الذكاء الاصطناعي القابل للتفسير في الاقتصاد</h1>
    <h1>Explainable AI for Economic Time Series</h1>
    <p>دليل شامل ومفصل للمنهجيات والمفاهيم | A Comprehensive Guide to Methods & Concepts</p>
</div>
""", unsafe_allow_html=True)

# Introduction Section
st.markdown("## 🎯 مقدمة | Introduction")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="info-card card-purple">
        <h3>🔍 ما هو XAI؟</h3>
        <p style="font-family: 'Tajawal', sans-serif; font-size: 1.1rem; line-height: 1.8;">
        <strong>الذكاء الاصطناعي القابل للتفسير (Explainable AI - XAI)</strong> هو مجال بحثي يهدف إلى جعل 
        قرارات نماذج التعلم الآلي والتعلم العميق مفهومة وشفافة للبشر. في مجال الاقتصاد والمالية، أصبح XAI 
        ضرورة استراتيجية وقانونية لتلبية المتطلبات التنظيمية مثل GDPR وBasel III/IV.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card card-blue">
        <h3>🔍 What is XAI?</h3>
        <p style="font-size: 1.05rem; line-height: 1.8;">
        <strong>Explainable Artificial Intelligence (XAI)</strong> is a research field that aims to make 
        machine learning and deep learning model decisions understandable and transparent to humans. 
        In economics and finance, XAI has become a strategic and legal necessity to meet regulatory 
        requirements such as GDPR and Basel III/IV.
        </p>
    </div>
    """, unsafe_allow_html=True)

# The Black Box Problem
st.markdown("## 🔲 مشكلة الصندوق الأسود | The Black Box Problem")

st.markdown("""
<div class="info-card card-peach">
    <h3>⚠️ التحدي الأساسي | The Core Challenge</h3>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="info-card card-pink" style="text-align: center;">
        <h4>📊 النماذج التقليدية</h4>
        <h4>Traditional Models</h4>
        <hr>
        <p><strong>الانحدار الخطي | Linear Regression</strong></p>
        <p><strong>VAR | نماذج الانحدار الذاتي المتجه</strong></p>
        <p style="color: #276749;">✅ شفافة ومفسرة</p>
        <p style="color: #276749;">✅ Transparent & Interpretable</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card card-purple" style="text-align: center;">
        <h4>⚡ المقايضة</h4>
        <h4>The Trade-off</h4>
        <hr>
        <p>🎯 <strong>الدقة</strong> vs <strong>التفسير</strong></p>
        <p>🎯 <strong>Accuracy</strong> vs <strong>Interpretability</strong></p>
        <br>
        <p style="font-size: 2rem;">⚖️</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="info-card card-blue" style="text-align: center;">
        <h4>🧠 النماذج المتقدمة</h4>
        <h4>Advanced Models</h4>
        <hr>
        <p><strong>RNN | الشبكات العصبية المتكررة</strong></p>
        <p><strong>Transformers | المحولات</strong></p>
        <p style="color: #c53030;">❌ صندوق أسود</p>
        <p style="color: #c53030;">❌ Black Box</p>
    </div>
    """, unsafe_allow_html=True)

# Interactive Visualization: Black Box Concept
st.markdown("### 📈 تصور تفاعلي: مفهوم الصندوق الأسود")

fig_blackbox = go.Figure()

# Input layer
fig_blackbox.add_trace(go.Scatter(
    x=[0.5, 0.5, 0.5, 0.5],
    y=[1, 2, 3, 4],
    mode='markers+text',
    marker=dict(size=40, color='#4facfe', symbol='circle'),
    text=['GDP', 'Interest Rate', 'Inflation', 'Unemployment'],
    textposition='middle left',
    name='المدخلات | Inputs'
))

# Black Box
fig_blackbox.add_shape(
    type="rect",
    x0=2, y0=0.5, x1=4, y1=4.5,
    fillcolor="#2d3748",
    line=dict(color="#1a202c", width=3),
    opacity=0.9
)

fig_blackbox.add_annotation(
    x=3, y=2.5,
    text="🔲<br>Black Box<br>الصندوق الأسود",
    showarrow=False,
    font=dict(size=16, color="white"),
    align="center"
)

# Output
fig_blackbox.add_trace(go.Scatter(
    x=[5.5],
    y=[2.5],
    mode='markers+text',
    marker=dict(size=60, color='#f093fb', symbol='circle'),
    text=['Prediction<br>التنبؤ'],
    textposition='middle right',
    name='المخرجات | Output'
))

# Arrows
for y in [1, 2, 3, 4]:
    fig_blackbox.add_annotation(
        x=2, y=y,
        ax=0.8, ay=y,
        xref='x', yref='y',
        axref='x', ayref='y',
        showarrow=True,
        arrowhead=2,
        arrowsize=1.5,
        arrowwidth=2,
        arrowcolor='#4facfe'
    )

fig_blackbox.add_annotation(
    x=5.2, y=2.5,
    ax=4.2, ay=2.5,
    xref='x', yref='y',
    axref='x', ayref='y',
    showarrow=True,
    arrowhead=2,
    arrowsize=1.5,
    arrowwidth=2,
    arrowcolor='#f093fb'
)

fig_blackbox.update_layout(
    title=dict(
        text="مشكلة الصندوق الأسود في التعلم الآلي | The Black Box Problem in ML",
        font=dict(size=18)
    ),
    showlegend=False,
    xaxis=dict(visible=False, range=[0, 7]),
    yaxis=dict(visible=False, range=[0, 5]),
    height=400,
    paper_bgcolor='rgba(248, 249, 255, 1)',
    plot_bgcolor='rgba(248, 249, 255, 1)'
)

st.plotly_chart(fig_blackbox, use_container_width=True)

# Mathematical Foundation
st.markdown("### 📐 الأساس الرياضي | Mathematical Foundation")

st.markdown("""
<div class="formula-box">
    <h4>النموذج الخطي التقليدي | Traditional Linear Model</h4>
</div>
""", unsafe_allow_html=True)

st.latex(r'''
y = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + ... + \beta_n x_n + \epsilon
''')

st.markdown("""
في النموذج الخطي، كل معامل $β_i$ يوفر رؤية مباشرة وعالمية للتأثيرات الهامشية.

In linear models, each coefficient $β_i$ provides a direct and global view of marginal effects.
""")

st.markdown("""
<div class="formula-box">
    <h4>نموذج الصندوق الأسود | Black Box Model</h4>
</div>
""", unsafe_allow_html=True)

st.latex(r'''
y = f(x_1, x_2, ..., x_n) \quad \text{where } f \text{ is complex/non-linear}
''')

st.markdown("""
في نماذج الصندوق الأسود، العلاقة $f$ معقدة وغير خطية، مما يجعل التفسير صعباً.

In black box models, the relationship $f$ is complex and non-linear, making interpretation difficult.
""")

# Taxonomy of XAI Methods
st.markdown("## 📊 تصنيف طرق XAI | Taxonomy of XAI Methods")

taxonomy_data = {
    'الفئة | Category': ['طرق الانتشار<br>Propagation', 'طرق الاضطراب<br>Perturbation', 
                         'الطرق السببية<br>Causal', 'آليات الانتباه<br>Attention'],
    'الأساليب | Methods': ['LRP, Integrated Gradients', 'SHAP, LIME, Permutation', 
                           'Causal SHAP, Do-Calculus', 'TFT, Self-Attention'],
    'النوع | Type': ['White-box', 'Model-agnostic', 'Interventional', 'Intrinsic'],
    'المزايا | Advantages': ['كشف التعرض غير الخطي', 'خصائص نظرية قوية', 
                              'تمييز السبب من الارتباط', 'تصور ذاكرة النموذج']
}

df_taxonomy = pd.DataFrame(taxonomy_data)

fig_taxonomy = go.Figure(data=[go.Table(
    header=dict(
        values=['<b>الفئة | Category</b>', '<b>الأساليب | Methods</b>', 
                '<b>النوع | Type</b>', '<b>المزايا | Advantages</b>'],
        fill_color='#667eea',
        font=dict(color='white', size=14),
        align='center',
        height=50
    ),
    cells=dict(
        values=[df_taxonomy['الفئة | Category'], df_taxonomy['الأساليب | Methods'],
                df_taxonomy['النوع | Type'], df_taxonomy['المزايا | Advantages']],
        fill_color=[['#ffeef8', '#e8f4fd', '#f3e8ff', '#fff5e8']],
        font=dict(size=13),
        align='center',
        height=60
    )
)])

fig_taxonomy.update_layout(
    title="تصنيف طرق XAI للسلاسل الزمنية الاقتصادية",
    height=350
)

st.plotly_chart(fig_taxonomy, use_container_width=True)

# Key Terminology Section
st.markdown("## 📖 المصطلحات الأساسية | Key Terminology")

terms = [
    ("Explainable AI (XAI)", "الذكاء الاصطناعي القابل للتفسير", 
     "AI systems designed to provide transparent, understandable decisions"),
    ("Feature Attribution", "إسناد الميزات", 
     "Methods to determine which input features contributed to a prediction"),
    ("Black Box Model", "نموذج الصندوق الأسود", 
     "Complex models whose internal decision process is not directly interpretable"),
    ("Interpretability", "قابلية التفسير", 
     "The degree to which a human can understand model predictions"),
    ("Local Explanation", "التفسير المحلي", 
     "Explanation for a single prediction instance"),
    ("Global Explanation", "التفسير العالمي", 
     "Overall understanding of model behavior across all predictions"),
    ("Shapley Value", "قيمة شابلي", 
     "Game-theoretic measure of fair contribution to a prediction"),
    ("Counterfactual", "السيناريو المعاكس للواقع", 
     "What-if analysis: what would change the prediction?"),
]

cols = st.columns(2)
for i, (en, ar, desc) in enumerate(terms):
    with cols[i % 2]:
        st.markdown(f"""
        <div class="info-card {'card-pink' if i % 4 == 0 else 'card-blue' if i % 4 == 1 else 'card-purple' if i % 4 == 2 else 'card-mint'}">
            <span class="term-box">{en}</span>
            <span class="term-box arabic-term">{ar}</span>
            <p style="margin-top: 1rem; color: #4a5568;">{desc}</p>
        </div>
        """, unsafe_allow_html=True)

# Challenges in Economic Time Series
st.markdown("## ⚠️ تحديات السلاسل الزمنية الاقتصادية | Challenges in Economic Time Series")

challenges = [
    ("🔄 Autocorrelation | الارتباط الذاتي", 
     "الملاحظات مترابطة زمنياً، مما يُعقد افتراض استقلالية الميزات"),
    ("📈 Non-stationarity | عدم الاستقرارية", 
     "التوزيعات الإحصائية تتغير عبر الزمن"),
    ("🌊 Seasonality | الموسمية", 
     "أنماط دورية منتظمة في البيانات"),
    ("🔀 Regime Shifts | تحولات النظام", 
     "تغييرات هيكلية مفاجئة في سلوك السلسلة"),
    ("📊 Mixed Frequencies | الترددات المختلطة", 
     "دمج بيانات يومية مع شهرية أو فصلية"),
]

for challenge, desc in challenges:
    st.markdown(f"""
    <div class="highlight-box">
        <h4>{challenge}</h4>
        <p>{desc}</p>
    </div>
    """, unsafe_allow_html=True)

# Guide Structure
st.markdown("## 📚 هيكل الدليل | Guide Structure")

st.markdown("""
<div class="info-card card-mint">
    <h3>🗂️ الصفحات المتاحة | Available Pages</h3>
    <ul style="font-size: 1.1rem; line-height: 2;">
        <li>📊 <strong>طرق الانتشار | Propagation Methods</strong> - LRP, Integrated Gradients</li>
        <li>🎯 <strong>SHAP</strong> - قيم شابلي والخصائص البديهية</li>
        <li>🔍 <strong>LIME</strong> - النماذج البديلة المحلية</li>
        <li>📈 <strong>ALE</strong> - التأثيرات المحلية المتراكمة</li>
        <li>🔢 <strong>Vector & Window SHAP</strong> - التكيفات الزمنية</li>
        <li>🔗 <strong>Causal XAI</strong> - الاستدلال السببي</li>
        <li>🔄 <strong>Counterfactuals</strong> - تحليل السيناريوهات</li>
        <li>📉 <strong>Regime Detection</strong> - كشف التغيرات الهيكلية</li>
        <li>🤖 <strong>Transformers</strong> - آليات الانتباه</li>
        <li>📊 <strong>Comparison</strong> - مقارنة شاملة للطرق</li>
    </ul>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 2rem;">
    <div class="author-badge">
        📖 دليل الذكاء الاصطناعي القابل للتفسير في الاقتصاد<br>
        إعداد: الدكتور مروان رودان | Dr. Merwan Roudan<br>
        <small>Comprehensive Guide to Explainable AI in Economics</small>
    </div>
</div>
""", unsafe_allow_html=True)
