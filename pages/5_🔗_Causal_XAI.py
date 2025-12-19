# -*- coding: utf-8 -*-
"""
Page 5: Causal XAI - Causal Inference and Causal SHAP
الذكاء الاصطناعي القابل للتفسير السببي
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import pandas as pd

st.set_page_config(
    page_title="Causal XAI | XAI السببي",
    page_icon="🔗",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700&family=Poppins:wght@300;400;500;600;700&display=swap');
    
    .page-header {
        background: linear-gradient(135deg, #00f2fe 0%, #4facfe 100%);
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
        border: 2px solid #00f2fe;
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
    
    .causal-box {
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
    <h1>🔗 Causal XAI</h1>
    <h2>الذكاء الاصطناعي القابل للتفسير السببي</h2>
    <p>من الارتباط إلى السببية | From Correlation to Causation</p>
</div>
""", unsafe_allow_html=True)

# The Critical Limitation
st.markdown("## ⚠️ القيد الحرج | The Critical Limitation")

st.markdown("""
<div class="warning-box">
    <h4>🚨 المشكلة الأساسية | The Core Problem</h4>
    <p style="font-size: 1.1rem; line-height: 1.8;">
    القيد الحرج لـ XAI التقليدي (بما في ذلك SHAP) هو أنه يصف <strong>الارتباطات التي يستخدمها النموذج</strong>، 
    وليس بالضرورة <strong>العلاقات السببية</strong>. في الاقتصاد، التمييز بين المتغير الذي يتنبأ بالنتيجة 
    والمتغير الذي يُسببها أساسي لتصميم السياسات.
    </p>
</div>
""", unsafe_allow_html=True)

# Classic Example
st.markdown("### 📊 مثال كلاسيكي | Classic Example")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="info-card card-peach">
        <h4>🚔 الارتباط الخادع</h4>
        <p>
        قد يتنبأ النموذج بشكل صحيح أن <strong>"المزيد من الشرطة"</strong> يرتبط بـ 
        <strong>"المزيد من الجريمة"</strong> (بسبب تخصيص الموارد للمناطق المشكلة).
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card card-mint">
        <h4>❌ الخطأ السببي</h4>
        <p>
        لكن الاستنتاج بأن <strong>تقليل الشرطة سيقلل الجريمة</strong> سيكون 
        <strong>خطأ سببياً كارثياً</strong>.
        </p>
    </div>
    """, unsafe_allow_html=True)

# Causal SHAP Introduction
st.markdown("---")
st.markdown("## 🎯 Causal Shapley Values")
st.markdown("### قيم شابلي السببية")

st.markdown("""
<div class="causal-box">
    <h4>💡 الحل: دمج Do-Calculus | Solution: Integrating Do-Calculus</h4>
    <p style="font-size: 1.1rem; line-height: 1.8;">
    <strong>Causal Shapley Values</strong> تدمج حساب "Do" لـ Judea Pearl في إطار شابلي. 
    بدلاً من التوقعات الشرطية، تستخدم <strong>التوقعات التدخلية</strong>.
    </p>
</div>
""", unsafe_allow_html=True)

# Mathematical Comparison
st.markdown("### 📐 المقارنة الرياضية | Mathematical Comparison")

comp_col = st.columns(2)

with comp_col[0]:
    st.markdown("""
    <div class="formula-box">
        <h4>SHAP القياسي | Standard SHAP</h4>
        <p>التوقع الشرطي | Conditional Expectation</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.latex(r'''
    v(S) = E[f(X) | X_S = x_S]
    ''')
    
    st.markdown("""
    **المشكلة**: إذا كانت الميزات مترابطة (مثل التضخم ومعدل الفائدة)، فإن قيمة SHAP لمعدل الفائدة 
    ستمتص جزءاً من تأثير التضخم.
    """)

with comp_col[1]:
    st.markdown("""
    <div class="formula-box">
        <h4>Causal SHAP</h4>
        <p>التوقع التدخلي | Interventional Expectation</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.latex(r'''
    v(S) = E[f(X) | do(X_S = x_S)]
    ''')
    
    st.markdown("""
    **الحل**: يُقطع الرابط السببي من الآباء إلى المتغيرات المُتدخَّل فيها، مما يضمن أن الرصيد المُسند 
    للميزة يعكس تأثيرها السببي.
    """)

# Do-Calculus Explanation
st.markdown("### 🔬 حساب Do | Do-Calculus")

st.markdown("""
<div class="info-card card-purple">
    <span class="term-box">Do-Calculus</span>
    <span class="term-box arabic-term">حساب التدخل</span>
    <hr>
    <p style="line-height: 1.8;">
    <strong>Do-Calculus</strong> هو إطار رياضي طوره Judea Pearl للتمييز بين:
    </p>
    <ul>
        <li><strong>الملاحظة (Observing)</strong>: $P(Y|X=x)$ - ما نلاحظه عندما يكون X يساوي x</li>
        <li><strong>التدخل (Intervening)</strong>: $P(Y|do(X=x))$ - ما يحدث عندما نُجبر X على أن يكون x</li>
    </ul>
</div>
""", unsafe_allow_html=True)

# DAG Visualization
st.markdown("### 📊 الرسم البياني الموجه غير الدوري (DAG)")
st.markdown("### Directed Acyclic Graph")

# Create a simple DAG visualization
fig_dag = go.Figure()

# Nodes
nodes = {
    'Tax Cut': (1, 3),
    'Disposable Income': (3, 3),
    'Consumer Spending': (5, 3),
    'Interest Rate': (2, 1.5),
    'Inflation': (4, 1.5)
}

# Add nodes
for node, (x, y) in nodes.items():
    fig_dag.add_trace(go.Scatter(
        x=[x], y=[y],
        mode='markers+text',
        marker=dict(size=50, color='#667eea' if 'Tax' in node else '#4facfe' if 'Spending' in node else '#f093fb'),
        text=[node],
        textposition='top center',
        name=node
    ))

# Add edges (arrows)
edges = [
    ('Tax Cut', 'Disposable Income'),
    ('Disposable Income', 'Consumer Spending'),
    ('Interest Rate', 'Disposable Income'),
    ('Interest Rate', 'Inflation'),
    ('Inflation', 'Consumer Spending')
]

for start, end in edges:
    x0, y0 = nodes[start]
    x1, y1 = nodes[end]
    fig_dag.add_annotation(
        x=x1, y=y1,
        ax=x0, ay=y0,
        xref='x', yref='y',
        axref='x', ayref='y',
        showarrow=True,
        arrowhead=2,
        arrowsize=1.5,
        arrowwidth=2,
        arrowcolor='#667eea'
    )

fig_dag.update_layout(
    title="DAG: العلاقات السببية في نموذج الإنفاق الاستهلاكي | Causal Relationships",
    showlegend=False,
    xaxis=dict(visible=False, range=[0, 6]),
    yaxis=dict(visible=False, range=[0.5, 4]),
    height=400,
    paper_bgcolor='rgba(248, 249, 255, 1)',
    plot_bgcolor='rgba(248, 249, 255, 1)'
)

st.plotly_chart(fig_dag, use_container_width=True)

# Direct vs Indirect Effects
st.markdown("---")
st.markdown("## 📊 التأثيرات المباشرة وغير المباشرة")
st.markdown("### Direct vs Indirect Effects")

st.markdown("""
<div class="causal-box">
    <h4>💡 ابتكار Causal SHAP الرئيسي</h4>
    <p style="font-size: 1.1rem; line-height: 1.8;">
    Causal SHAP يمكنه <strong>تفكيك التأثير الكلي</strong> إلى:
    </p>
    <ul>
        <li><strong>التأثيرات المباشرة (Direct Effects)</strong>: التأثير الفوري للمتغير على الهدف</li>
        <li><strong>التأثيرات غير المباشرة (Indirect Effects)</strong>: التأثير المتوسط عبر متغيرات أخرى</li>
    </ul>
</div>
""", unsafe_allow_html=True)

# Example
st.markdown("### 📊 مثال: السياسة المالية | Example: Fiscal Policy")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="info-card card-blue">
        <h4>SHAP القياسي</h4>
        <p>
        قد يُسند معظم التأثير إلى <strong>"الدخل المتاح"</strong> إذا كان المتنبئ الأقرب.
        </p>
        <p style="text-align: center; font-size: 1.5rem;">
        📊 الدخل المتاح: <strong>80%</strong><br>
        💰 تخفيض الضرائب: <strong>10%</strong>
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card card-mint">
        <h4>Causal SHAP</h4>
        <p>
        يُسند رصيد <strong>"السبب الجذري"</strong> لتخفيض الضرائب، معترفاً بأن زيادة الدخل كانت تأثيراً تابعاً.
        </p>
        <p style="text-align: center; font-size: 1.5rem;">
        💰 تخفيض الضرائب: <strong>70%</strong><br>
        📊 الدخل المتاح: <strong>20%</strong>
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="info-card card-purple">
    <h4>🏛️ أهمية هذا التمييز لمحاكاة السياسة المالية</h4>
    <p>
    هذا التمييز حيوي لمحاكاة السياسة المالية. يساعد صناع السياسات على فهم أي المتغيرات هي 
    <strong>الرافعات السببية الحقيقية</strong> التي يمكن التدخل فيها لتحقيق النتائج المرجوة.
    </p>
</div>
""", unsafe_allow_html=True)

# Effect Decomposition Visualization
st.markdown("### 📊 تصور تفكيك التأثيرات | Effect Decomposition")

variables = ['Tax Cut\nتخفيض الضرائب', 'Interest Rate\nمعدل الفائدة', 
             'Disposable Income\nالدخل المتاح', 'Inflation\nالتضخم']
direct_effects = [0.35, -0.15, 0.20, -0.10]
indirect_effects = [0.35, -0.10, 0.05, -0.05]

fig_effects = go.Figure()

fig_effects.add_trace(go.Bar(
    name='Direct Effect | التأثير المباشر',
    y=variables,
    x=direct_effects,
    orientation='h',
    marker_color='#4facfe'
))

fig_effects.add_trace(go.Bar(
    name='Indirect Effect | التأثير غير المباشر',
    y=variables,
    x=indirect_effects,
    orientation='h',
    marker_color='#f093fb'
))

fig_effects.update_layout(
    title="تفكيك التأثيرات السببية | Causal Effect Decomposition",
    xaxis_title="التأثير على الإنفاق الاستهلاكي | Effect on Consumer Spending",
    barmode='stack',
    height=400,
    paper_bgcolor='rgba(248, 249, 255, 1)',
    plot_bgcolor='rgba(248, 249, 255, 1)'
)

st.plotly_chart(fig_effects, use_container_width=True)

# Challenges
st.markdown("---")
st.markdown("## ⚠️ التحديات والقيود | Challenges & Limitations")

challenges = st.columns(2)

with challenges[0]:
    st.markdown("""
    <div class="info-card card-peach">
        <h4>📊 الحاجة إلى DAG معروف</h4>
        <p>
        تنفيذ Causal SHAP يتطلب معرفة (أو اكتشاف) <strong>الرسم البياني السببي (DAG)</strong>. 
        في القياس الاقتصادي، هذا يتوافق مع التعريف الهيكلي.
        </p>
    </div>
    """, unsafe_allow_html=True)

with challenges[1]:
    st.markdown("""
    <div class="info-card card-purple">
        <h4>🔍 عندما يكون DAG غير معروف</h4>
        <p>
        عندما يكون الرسم البياني السببي غير معروف، تكون هناك حاجة إلى:
        </p>
        <ul>
            <li>خوارزميات <strong>الاكتشاف السببي</strong></li>
            <li>معرفة الخبراء (<strong>البريورات</strong>)</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Asymmetric Shapley Values
st.markdown("### 🔄 قيم شابلي غير المتماثلة | Asymmetric Shapley Values (ASV)")

st.markdown("""
<div class="causal-box">
    <h4>💡 حل وسط | A Middle Ground</h4>
    <p>
    <strong>Asymmetric Shapley Values (ASV)</strong> تُخفف من بديهية التماثل لدمج 
    <strong>معلومات سببية جزئية</strong>، مما يسمح بتفسيرات أكثر دقة تحترم الاتجاه الزمني للمتغيرات الاقتصادية.
    </p>
</div>
""", unsafe_allow_html=True)

# Summary Table
st.markdown("---")
st.markdown("## 📋 ملخص المقارنة | Comparison Summary")

comparison_data = {
    'الخاصية | Property': ['نوع التوقع | Expectation Type', 'التعامل مع الارتباط | Correlation Handling',
                           'تفكيك التأثيرات | Effect Decomposition', 'المتطلبات | Requirements',
                           'الاستخدام الأمثل | Best Use'],
    'Standard SHAP': ['شرطي | Conditional', '❌ يمتص التأثيرات', '❌ لا', 'النموذج فقط', 'التفسير الوصفي'],
    'Causal SHAP': ['تدخلي | Interventional', '✅ يفصل التأثيرات', '✅ مباشر/غير مباشر', 'النموذج + DAG', 'تصميم السياسات']
}

df_comp = pd.DataFrame(comparison_data)

fig_table = go.Figure(data=[go.Table(
    header=dict(
        values=['<b>الخاصية | Property</b>', '<b>Standard SHAP</b>', '<b>Causal SHAP</b>'],
        fill_color='#00f2fe',
        font=dict(color='white', size=14),
        align='center',
        height=40
    ),
    cells=dict(
        values=[df_comp['الخاصية | Property'], df_comp['Standard SHAP'], df_comp['Causal SHAP']],
        fill_color=[['#ffeef8', '#e8f4fd', '#f3e8ff', '#fff5e8', '#e8fff4']],
        font=dict(size=13),
        align='center',
        height=35
    )
)])

fig_table.update_layout(height=300)
st.plotly_chart(fig_table, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #00f2fe 0%, #4facfe 100%); 
            border-radius: 12px; color: white;">
    <p>📖 إعداد: الدكتور مروان رودان | Dr. Merwan Roudan</p>
</div>
""", unsafe_allow_html=True)
