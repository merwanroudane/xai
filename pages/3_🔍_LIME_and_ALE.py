# -*- coding: utf-8 -*-
"""
Page 3: LIME & ALE - Local Interpretable Methods
الطرق التفسيرية المحلية
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import pandas as pd

st.set_page_config(
    page_title="LIME & ALE | الطرق المحلية",
    page_icon="🔍",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700&family=Poppins:wght@300;400;500;600;700&display=swap');
    
    .page-header {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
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
        border: 2px solid #4facfe;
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
    
    .warning-box {
        background: linear-gradient(135deg, #fff5e8 0%, #ffeef8 100%);
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        border-left: 5px solid #f5576c;
    }
</style>
""", unsafe_allow_html=True)

# Page Header
st.markdown("""
<div class="page-header">
    <h1>🔍 LIME & ALE</h1>
    <h2>Local Interpretable Model-agnostic Explanations & Accumulated Local Effects</h2>
    <p>الطرق التفسيرية المحلية والتأثيرات المحلية المتراكمة</p>
</div>
""", unsafe_allow_html=True)

# LIME Section
st.markdown("## 🍋 LIME - Local Interpretable Model-agnostic Explanations")
st.markdown("### التفسيرات المحلية القابلة للتفسير اللاأدرية للنموذج")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="info-card card-blue">
        <h3>ما هو LIME؟</h3>
        <span class="term-box">LIME</span>
        <span class="term-box arabic-term">النموذج البديل المحلي</span>
        <hr>
        <p style="font-family: 'Tajawal', sans-serif; line-height: 1.8;">
        LIME يفسر تنبؤات أي نموذج صندوق أسود عن طريق <strong>تقريب سلوكه محلياً</strong> 
        بنموذج قابل للتفسير، عادةً انحدار خطي متناثر (Lasso).
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card card-purple">
        <h3>What is LIME?</h3>
        <p style="line-height: 1.8;">
        LIME explains predictions of any black-box model by <strong>locally approximating its behavior</strong> 
        with an interpretable model, usually sparse linear regression (Lasso).
        </p>
        <p><strong>Reference:</strong> Ribeiro et al. (2016)</p>
    </div>
    """, unsafe_allow_html=True)

# LIME Mechanism
st.markdown("### ⚙️ آلية عمل LIME | LIME Mechanism")

steps = [
    ("1️⃣", "اختيار المثال", "Select Instance", "اختر المثال الذي تريد تفسير تنبؤه"),
    ("2️⃣", "توليد العينات", "Generate Samples", "أضف اضطرابات للمدخلات حول المثال المختار"),
    ("3️⃣", "الحصول على التنبؤات", "Get Predictions", "احصل على تنبؤات النموذج المعقد للعينات الجديدة"),
    ("4️⃣", "تدريب النموذج البديل", "Fit Surrogate", "درّب نموذج خطي مُرجح بالقرب من المثال"),
    ("5️⃣", "استخراج الأوزان", "Extract Weights", "الأوزان تُظهر تأثير كل متغير على التنبؤ")
]

step_cols = st.columns(5)
for i, (num, ar, en, desc) in enumerate(steps):
    with step_cols[i]:
        st.markdown(f"""
        <div class="info-card card-{'mint' if i % 2 == 0 else 'pink'}" style="text-align: center; min-height: 200px;">
            <h2>{num}</h2>
            <h4>{ar}</h4>
            <h5>{en}</h5>
            <hr>
            <p style="font-size: 0.85rem;">{desc}</p>
        </div>
        """, unsafe_allow_html=True)

# Mathematical Formulation
st.markdown("### 📐 الصيغة الرياضية | Mathematical Formulation")

st.markdown("""
<div class="formula-box">
    <h4>دالة الهدف لـ LIME | LIME Objective Function</h4>
</div>
""", unsafe_allow_html=True)

st.latex(r'''
\xi(x) = \underset{g \in G}{\arg\min} \; \mathcal{L}(f, g, \pi_x) + \Omega(g)
''')

st.markdown("""
حيث:
- $f$ : النموذج المعقد (الصندوق الأسود)
- $g$ : النموذج البديل القابل للتفسير
- $G$ : فئة النماذج القابلة للتفسير (مثل الانحدار الخطي)
- $π_x$ : دالة القرب التي تُعطي وزناً أكبر للعينات القريبة من $x$
- $L$ : دالة الخسارة (تقيس مدى تقريب $g$ لـ $f$ محلياً)
- $Ω(g)$ : عقوبة التعقيد (لضمان البساطة)

Where:
- $f$ : Complex model (black box)
- $g$ : Interpretable surrogate model
- $G$ : Class of interpretable models (e.g., linear regression)
- $π_x$ : Proximity function giving higher weight to samples near $x$
- $L$ : Loss function (measures how well $g$ approximates $f$ locally)
- $Ω(g)$ : Complexity penalty (ensures simplicity)
""")

st.markdown("""
<div class="formula-box">
    <h4>دالة الوزن (القرب) | Proximity/Weighting Function</h4>
</div>
""", unsafe_allow_html=True)

st.latex(r'''
\pi_x(z) = \exp\left(-\frac{D(x, z)^2}{\sigma^2}\right)
''')

# Visualization of LIME
st.markdown("### 📊 تصور عمل LIME | LIME Visualization")

np.random.seed(42)

# Generate complex decision boundary
x_range = np.linspace(-3, 3, 100)
y_range = np.linspace(-3, 3, 100)
X, Y = np.meshgrid(x_range, y_range)
Z = np.sin(X) * np.cos(Y) + 0.5 * X

# Point of interest
poi = (1.0, 0.5)

# Generate perturbations around point
n_perturbations = 50
perturbations_x = poi[0] + np.random.randn(n_perturbations) * 0.5
perturbations_y = poi[1] + np.random.randn(n_perturbations) * 0.5

fig_lime = go.Figure()

# Complex decision boundary
fig_lime.add_trace(go.Contour(
    x=x_range, y=y_range, z=Z,
    colorscale='RdBu',
    opacity=0.6,
    name='Complex Model\nالنموذج المعقد',
    showscale=False
))

# Perturbations
fig_lime.add_trace(go.Scatter(
    x=perturbations_x, y=perturbations_y,
    mode='markers',
    marker=dict(size=8, color='#f093fb', opacity=0.6),
    name='Perturbations\nالاضطرابات'
))

# Point of interest
fig_lime.add_trace(go.Scatter(
    x=[poi[0]], y=[poi[1]],
    mode='markers',
    marker=dict(size=20, color='#f5576c', symbol='star'),
    name='Instance\nالمثال'
))

# Local linear approximation (simplified)
slope = 0.8
intercept = poi[1] - slope * poi[0]
line_x = np.linspace(poi[0] - 1.5, poi[0] + 1.5, 50)
line_y = slope * line_x + intercept

fig_lime.add_trace(go.Scatter(
    x=line_x, y=line_y,
    mode='lines',
    line=dict(color='#667eea', width=4, dash='dash'),
    name='Local Linear Approximation\nالتقريب الخطي المحلي'
))

fig_lime.update_layout(
    title="LIME: تقريب محلي خطي لنموذج معقد | Local Linear Approximation of Complex Model",
    xaxis_title="Feature 1 | الميزة 1",
    yaxis_title="Feature 2 | الميزة 2",
    height=500,
    paper_bgcolor='rgba(248, 249, 255, 1)',
    plot_bgcolor='rgba(248, 249, 255, 1)'
)

st.plotly_chart(fig_lime, use_container_width=True)

# LIME Limitations in Time Series
st.markdown("### ⚠️ قيود LIME في السلاسل الزمنية | LIME Limitations in Time Series")

st.markdown("""
<div class="warning-box">
    <h4>🚨 التحدي الرئيسي: عدم الاستقرار الزمني</h4>
    <p>
    LIME يوفر تفسيرات <strong>محلية فقط</strong> بدون القدرة على التعميم عالمياً بالاتساق الرياضي الذي يوفره SHAP.
    </p>
    <ul>
        <li><strong>تعريف "المحلي" في الزمن:</strong> هل نعتبر النقاط المجاورة زمنياً أو النقاط ذات القيم الماضية المتشابهة؟</li>
        <li><strong>كسر البنية الزمنية:</strong> اضطرابات LIME القياسية (إضافة ضوضاء غاوسية) يمكن أن تخلق نقاط بيانات تنتهك التبعيات الزمنية</li>
        <li><strong>عدم الاستقرار:</strong> التفسير للوقت $t$ و $t+1$ قد يتغير بشكل جذري حتى لو كان النموذج مستقراً</li>
    </ul>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="info-card card-mint">
    <h4>💡 الحل: TS-MULE</h4>
    <p>
    <strong>TS-MULE (Schlegel et al., 2021)</strong> يكيّف LIME لتقسيم السلاسل الزمنية إلى نوافذ أو مكونات 
    تردد ذات معنى بدلاً من اضطراب النقاط الفردية، مما يحافظ على البنية الزمنية بشكل أفضل.
    </p>
</div>
""", unsafe_allow_html=True)

# ALE Section
st.markdown("---")
st.markdown("## 📈 ALE - Accumulated Local Effects")
st.markdown("### التأثيرات المحلية المتراكمة")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="info-card card-purple">
        <h3>ما هو ALE؟</h3>
        <span class="term-box">Accumulated Local Effects</span>
        <span class="term-box arabic-term">التأثيرات المحلية المتراكمة</span>
        <hr>
        <p style="font-family: 'Tajawal', sans-serif; line-height: 1.8;">
        تقنية تفسير <strong>لاأدرية للنموذج</strong> تقيس كيف تؤثر الميزات الفردية على دالة التنبؤ مع مراعاة 
        التوزيع التجريبي والتبعيات بين المدخلات.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card card-blue">
        <h3>What is ALE?</h3>
        <p style="line-height: 1.8;">
        A <strong>model-agnostic, post-hoc</strong> explainability technique that quantifies how 
        individual features influence a fitted predictive function while accounting for the 
        empirical distribution and dependencies among inputs.
        </p>
        <p><strong>Reference:</strong> Apley & Zhu (2020)</p>
    </div>
    """, unsafe_allow_html=True)

# ALE vs PDP
st.markdown("### 🆚 ALE مقابل PDP | ALE vs PDP")

comparison_col1, comparison_col2 = st.columns(2)

with comparison_col1:
    st.markdown("""
    <div class="info-card card-peach">
        <h4>❌ PDP (Partial Dependence Plots)</h4>
        <p>
        يحسب متوسط التنبؤات على التوزيع الهامشي للميزات الأخرى، مما قد يؤدي إلى:
        </p>
        <ul>
            <li>استقراء في مناطق غير واقعية</li>
            <li>تحيز من الارتباط بين الميزات</li>
            <li>نتائج مضللة مع البيانات المترابطة</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.latex(r'''
    \hat{f}_{PDP}(x_S) = E_{X_C}[\hat{f}(x_S, X_C)]
    ''')

with comparison_col2:
    st.markdown("""
    <div class="info-card card-mint">
        <h4>✅ ALE (Accumulated Local Effects)</h4>
        <p>
        يحسب التغييرات المحلية ضمن فترات صغيرة ثم يجمعها، مما يؤدي إلى:
        </p>
        <ul>
            <li>عدم استقراء خارج البيانات</li>
            <li>مقاومة للارتباط بين الميزات</li>
            <li>تقدير أكثر دقة للتأثيرات</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.latex(r'''
    \hat{f}_{ALE}(x) = \int_{x_{min}}^{x} E\left[\frac{\partial \hat{f}}{\partial x}\Big|X=z\right] dz
    ''')

# ALE Formula
st.markdown("### 📐 الصيغة الرياضية لـ ALE | ALE Mathematical Formula")

st.markdown("""
<div class="formula-box">
    <h4>صيغة ALE المنفصلة | Discrete ALE Formula</h4>
</div>
""", unsafe_allow_html=True)

st.latex(r'''
\hat{f}_{j,ALE}(x) = \sum_{k=1}^{k_j(x)} \frac{1}{n_j(k)} \sum_{i: x_j^{(i)} \in N_j(k)} \left[ \hat{f}(z_{k,j}, x_{-j}^{(i)}) - \hat{f}(z_{k-1,j}, x_{-j}^{(i)}) \right]
''')

st.markdown("""
حيث:
- $N_j(k)$ : الفترة $k$ للميزة $j$
- $z_{k,j}$ : الحد الأعلى للفترة $k$
- $n_j(k)$ : عدد الملاحظات في الفترة $k$

Where:
- $N_j(k)$ : Interval $k$ for feature $j$
- $z_{k,j}$ : Upper bound of interval $k$
- $n_j(k)$ : Number of observations in interval $k$
""")

# ALE Visualization
st.markdown("### 📊 تصور ALE | ALE Visualization")

# Generate ALE plot data
np.random.seed(42)
x_feature = np.linspace(0, 10, 100)
ale_effect = 0.5 * np.sin(x_feature) + 0.1 * x_feature - 0.5

fig_ale = go.Figure()

fig_ale.add_trace(go.Scatter(
    x=x_feature,
    y=ale_effect,
    mode='lines',
    fill='tozeroy',
    fillcolor='rgba(102, 126, 234, 0.3)',
    line=dict(color='#667eea', width=3),
    name='ALE Effect\nتأثير ALE'
))

fig_ale.add_hline(y=0, line_dash="dash", line_color="gray")

fig_ale.update_layout(
    title="ALE Plot: تأثير الميزة على التنبؤ | Feature Effect on Prediction",
    xaxis_title="قيمة الميزة | Feature Value",
    yaxis_title="تأثير ALE | ALE Effect",
    height=400,
    paper_bgcolor='rgba(248, 249, 255, 1)',
    plot_bgcolor='rgba(248, 249, 255, 1)'
)

st.plotly_chart(fig_ale, use_container_width=True)

# ALE Properties
st.markdown("### ✅ خصائص ALE | ALE Properties")

props_col = st.columns(3)

with props_col[0]:
    st.markdown("""
    <div class="info-card card-mint">
        <h4>🎯 Centered</h4>
        <h4>متمركز</h4>
        <hr>
        <p>متوسط ALE يساوي صفر</p>
    </div>
    """, unsafe_allow_html=True)
    st.latex(r'E[\hat{f}_{ALE}(X)] = 0')

with props_col[1]:
    st.markdown("""
    <div class="info-card card-purple">
        <h4>🔗 Correlation-Robust</h4>
        <h4>مقاوم للارتباط</h4>
        <hr>
        <p>يعمل جيداً مع الميزات المترابطة</p>
    </div>
    """, unsafe_allow_html=True)

with props_col[2]:
    st.markdown("""
    <div class="info-card card-pink">
        <h4>📊 Local</h4>
        <h4>محلي</h4>
        <hr>
        <p>يستخدم التغييرات المحلية فقط</p>
    </div>
    """, unsafe_allow_html=True)

# Applications in Economics
st.markdown("---")
st.markdown("## 💼 التطبيقات الاقتصادية | Economic Applications")

st.markdown("""
<div class="info-card card-blue">
    <h4>📈 تنبؤ التقلب والتباين المحقق</h4>
    <p>
    في أبحاث التنبؤ بالتقلب، تساعد تصورات ALE في تحديد كيف تؤثر المقاييس المتأخرة والمتنبئات 
    الاقتصادية الكلية على التنبؤات، كاشفةً أنماطاً مثل العتبات وتحولات النظام والحساسيات غير الخطية.
    </p>
    <h4>📈 Volatility and Realized Variance Forecasting</h4>
    <p>
    In volatility forecasting research, ALE visualizations help identify how lagged measures 
    and macroeconomic predictors affect forecasts, revealing patterns such as thresholds, 
    regime shifts, or nonlinear sensitivities (Christensen et al., 2023).
    </p>
</div>
""", unsafe_allow_html=True)

# Comparison Table
st.markdown("---")
st.markdown("## 📋 ملخص المقارنة | Comparison Summary")

comparison_data = {
    'الخاصية | Property': ['النوع | Type', 'النطاق | Scope', 'الارتباط | Correlation', 
                           'التفسير | Interpretation', 'التعقيد | Complexity', 'الاستخدام الأمثل | Best Use'],
    'LIME': ['Model-agnostic', 'محلي | Local', '⚠️ حساس', 'بديهي وبسيط', 'متوسط', 'تفسير تنبؤات فردية'],
    'ALE': ['Model-agnostic', 'عالمي | Global', '✅ مقاوم', 'تأثيرات الميزات', 'متوسط', 'فهم علاقات الميزات']
}

df_comp = pd.DataFrame(comparison_data)

fig_table = go.Figure(data=[go.Table(
    header=dict(
        values=['<b>الخاصية | Property</b>', '<b>LIME</b>', '<b>ALE</b>'],
        fill_color='#4facfe',
        font=dict(color='white', size=14),
        align='center',
        height=40
    ),
    cells=dict(
        values=[df_comp['الخاصية | Property'], df_comp['LIME'], df_comp['ALE']],
        fill_color=[['#ffeef8', '#e8f4fd', '#f3e8ff', '#fff5e8', '#e8fff4', '#ffeef8']],
        font=dict(size=13),
        align='center',
        height=35
    )
)])

fig_table.update_layout(height=320)
st.plotly_chart(fig_table, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); 
            border-radius: 12px; color: white;">
    <p>📖 إعداد: الدكتور مروان رودان | Dr. Merwan Roudan</p>
</div>
""", unsafe_allow_html=True)
