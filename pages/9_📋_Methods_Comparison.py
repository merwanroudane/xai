import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

st.set_page_config(
    page_title="Methods Comparison & Conclusion",
    page_icon="📋",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700&family=Poppins:wght@400;500;600;700&display=swap');

.main-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
    padding: 2rem;
    border-radius: 15px;
    margin-bottom: 2rem;
    text-align: center;
    color: white;
}

.arabic-text {
    font-family: 'Tajawal', sans-serif;
    direction: rtl;
    text-align: right;
}

.english-text {
    font-family: 'Poppins', sans-serif;
}

.category-propagation {
    background: linear-gradient(135deg, #dbeafe 0%, #bfdbfe 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #3b82f6;
    margin: 1rem 0;
    box-shadow: 0 4px 15px rgba(0,0,0,0.08);
}

.category-perturbation {
    background: linear-gradient(135deg, #dcfce7 0%, #bbf7d0 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #22c55e;
    margin: 1rem 0;
    box-shadow: 0 4px 15px rgba(0,0,0,0.08);
}

.category-temporal {
    background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #f59e0b;
    margin: 1rem 0;
    box-shadow: 0 4px 15px rgba(0,0,0,0.08);
}

.category-intrinsic {
    background: linear-gradient(135deg, #f3e8ff 0%, #e9d5ff 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #a855f7;
    margin: 1rem 0;
    box-shadow: 0 4px 15px rgba(0,0,0,0.08);
}

.recommendation-card {
    background: linear-gradient(135deg, #fce7f3 0%, #fbcfe8 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #ec4899;
    margin: 1rem 0;
    box-shadow: 0 4px 15px rgba(0,0,0,0.08);
}

.formula-box {
    background: linear-gradient(135deg, #faf5ff 0%, #f3e8ff 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border: 2px solid #9f7aea;
    margin: 1rem 0;
    text-align: center;
}

.conclusion-card {
    background: linear-gradient(135deg, #ecfeff 0%, #cffafe 100%);
    padding: 1.5rem;
    border-radius: 12px;
    border-left: 4px solid #06b6d4;
    margin: 1rem 0;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    background: linear-gradient(135deg, #e0e7ff 0%, #c7d2fe 100%);
    border-radius: 8px;
    padding: 10px 20px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1 style="margin:0; font-size: 2.5rem;">📋 Comprehensive XAI Methods Comparison</h1>
    <h2 class="arabic-text" style="margin:0.5rem 0;">مقارنة شاملة لطرق الذكاء الاصطناعي القابل للتفسير</h2>
    <p style="margin-top: 1rem; opacity: 0.9;">Choosing the Right Method for Your Economic Application</p>
</div>
""", unsafe_allow_html=True)

# Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Method Taxonomy | تصنيف الطرق",
    "⚖️ Detailed Comparison | مقارنة تفصيلية",
    "🎯 Selection Guide | دليل الاختيار",
    "📚 Conclusion | الخلاصة"
])

with tab1:
    st.markdown("## 🗂️ XAI Methods Taxonomy / تصنيف طرق XAI")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="category-propagation">
            <h4>🔵 Propagation Methods / طرق الانتشار</h4>
            <p class="english-text">
                Trace relevance scores <strong>backward</strong> through network layers.
            </p>
            <ul class="english-text">
                <li><strong>LRP:</strong> Layer-wise Relevance Propagation</li>
                <li><strong>Integrated Gradients:</strong> Path integration method</li>
                <li><strong>DeepLIFT:</strong> Reference-based attribution</li>
            </ul>
            <p class="arabic-text">
                تتبع درجات الصلة <strong>للخلف</strong> عبر طبقات الشبكة.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="category-perturbation">
            <h4>🟢 Perturbation Methods / طرق الاضطراب</h4>
            <p class="english-text">
                Modify inputs and observe <strong>output changes</strong>.
            </p>
            <ul class="english-text">
                <li><strong>SHAP:</strong> Shapley value-based attribution</li>
                <li><strong>LIME:</strong> Local linear approximation</li>
                <li><strong>ALE:</strong> Accumulated Local Effects</li>
            </ul>
            <p class="arabic-text">
                تعديل المدخلات ومراقبة <strong>تغييرات المخرجات</strong>.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="category-temporal">
            <h4>🟡 Temporal Adaptations / التكيفات الزمنية</h4>
            <p class="english-text">
                Extensions for <strong>time series data</strong>.
            </p>
            <ul class="english-text">
                <li><strong>Vector SHAP:</strong> Grouped lag attribution</li>
                <li><strong>WindowSHAP:</strong> Temporal window-based</li>
                <li><strong>TS-MULE:</strong> Time series LIME adaptation</li>
            </ul>
            <p class="arabic-text">
                امتدادات <strong>لبيانات السلاسل الزمنية</strong>.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="category-intrinsic">
            <h4>🟣 Intrinsic Methods / الطرق الجوهرية</h4>
            <p class="english-text">
                Interpretability <strong>built into</strong> model architecture.
            </p>
            <ul class="english-text">
                <li><strong>Attention:</strong> Self-attention weights</li>
                <li><strong>TFT:</strong> Variable selection networks</li>
                <li><strong>Anchors:</strong> Rule-based explanations</li>
            </ul>
            <p class="arabic-text">
                قابلية التفسير <strong>مدمجة في</strong> بنية النموذج.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # Visual taxonomy tree
    st.markdown("### 🌳 XAI Taxonomy Tree / شجرة تصنيف XAI")
    
    fig_tree = go.Figure()
    
    # Tree structure
    nodes = {
        'XAI Methods': (0.5, 1.0),
        'Post-hoc': (0.25, 0.75),
        'Intrinsic': (0.75, 0.75),
        'Propagation': (0.1, 0.5),
        'Perturbation': (0.35, 0.5),
        'Temporal': (0.6, 0.5),
        'Attention': (0.85, 0.5),
        'LRP': (0.05, 0.25),
        'IG': (0.15, 0.25),
        'SHAP': (0.28, 0.25),
        'LIME': (0.35, 0.25),
        'ALE': (0.42, 0.25),
        'VectorSHAP': (0.55, 0.25),
        'WindowSHAP': (0.65, 0.25),
        'TFT': (0.80, 0.25),
        'Anchors': (0.90, 0.25)
    }
    
    colors = {
        'XAI Methods': '#667eea',
        'Post-hoc': '#94a3b8',
        'Intrinsic': '#a855f7',
        'Propagation': '#3b82f6',
        'Perturbation': '#22c55e',
        'Temporal': '#f59e0b',
        'Attention': '#a855f7',
        'LRP': '#60a5fa', 'IG': '#60a5fa',
        'SHAP': '#4ade80', 'LIME': '#4ade80', 'ALE': '#4ade80',
        'VectorSHAP': '#fbbf24', 'WindowSHAP': '#fbbf24',
        'TFT': '#c084fc', 'Anchors': '#c084fc'
    }
    
    # Draw nodes
    for name, (x, y) in nodes.items():
        fig_tree.add_trace(go.Scatter(
            x=[x], y=[y],
            mode='markers+text',
            marker=dict(size=25, color=colors[name]),
            text=[name],
            textposition='bottom center',
            textfont=dict(size=9),
            showlegend=False
        ))
    
    # Draw edges
    edges = [
        ('XAI Methods', 'Post-hoc'), ('XAI Methods', 'Intrinsic'),
        ('Post-hoc', 'Propagation'), ('Post-hoc', 'Perturbation'), ('Post-hoc', 'Temporal'),
        ('Intrinsic', 'Attention'),
        ('Propagation', 'LRP'), ('Propagation', 'IG'),
        ('Perturbation', 'SHAP'), ('Perturbation', 'LIME'), ('Perturbation', 'ALE'),
        ('Temporal', 'VectorSHAP'), ('Temporal', 'WindowSHAP'),
        ('Attention', 'TFT'), ('Attention', 'Anchors')
    ]
    
    for parent, child in edges:
        px, py = nodes[parent]
        cx, cy = nodes[child]
        fig_tree.add_trace(go.Scatter(
            x=[px, cx], y=[py, cy],
            mode='lines',
            line=dict(color='#cbd5e1', width=2),
            showlegend=False
        ))
    
    fig_tree.update_layout(
        height=450,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='#fafafa',
        xaxis=dict(visible=False, range=[-0.05, 1.05]),
        yaxis=dict(visible=False, range=[0.1, 1.1])
    )
    
    st.plotly_chart(fig_tree, use_container_width=True)

with tab2:
    st.markdown("## ⚖️ Detailed Method Comparison / مقارنة تفصيلية للطرق")
    
    # Comprehensive comparison table
    comparison_data = {
        'Method': ['LRP', 'Integrated Gradients', 'SHAP (Kernel)', 'LIME', 'ALE', 
                   'Vector SHAP', 'WindowSHAP', 'Attention/TFT', 'Causal SHAP', 'Anchors'],
        'الطريقة': ['LRP', 'التكاملات المتدرجة', 'SHAP (النواة)', 'LIME', 'ALE',
                   'Vector SHAP', 'WindowSHAP', 'الانتباه/TFT', 'SHAP السببي', 'المراسي'],
        'Type': ['Propagation', 'Propagation', 'Perturbation', 'Perturbation', 'Perturbation',
                'Temporal', 'Temporal', 'Intrinsic', 'Causal', 'Rule-based'],
        'Model Agnostic': ['❌', '❌', '✅', '✅', '✅', '✅', '✅', '❌', '✅', '✅'],
        'Time Series': ['⚠️', '⚠️', '⚠️', '❌', '✅', '✅', '✅', '✅', '⚠️', '⚠️'],
        'Computation': ['Fast', 'Medium', 'Slow', 'Medium', 'Fast', 'Medium', 'Medium', 'Built-in', 'Slow', 'Medium'],
        'Local/Global': ['Both', 'Local', 'Both', 'Local', 'Global', 'Both', 'Both', 'Both', 'Both', 'Local'],
        'Axioms': ['Conservation', 'Completeness', 'Efficiency+', 'Locality', 'Centered', 
                  'Vector Eff.', 'Window Eff.', 'N/A', 'Do-calculus', 'Precision']
    }
    
    df_comparison = pd.DataFrame(comparison_data)
    
    fig_table = go.Figure(data=[go.Table(
        header=dict(
            values=['<b>Method</b>', '<b>الطريقة</b>', '<b>Type</b>', '<b>Model Agnostic</b>', 
                   '<b>Time Series</b>', '<b>Computation</b>', '<b>Scope</b>', '<b>Key Property</b>'],
            fill_color='#667eea',
            font=dict(color='white', size=12),
            align='center',
            height=35
        ),
        cells=dict(
            values=[df_comparison[col] for col in df_comparison.columns],
            fill_color=[['#f8fafc', '#f1f5f9'] * 5],
            align='center',
            font=dict(size=11),
            height=28
        )
    )])
    
    fig_table.update_layout(height=400)
    st.plotly_chart(fig_table, use_container_width=True)
    
    # Radar chart comparison
    st.markdown("### 📊 Method Characteristics Radar / رادار خصائص الطرق")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Radar chart for selected methods
        categories = ['Accuracy', 'Speed', 'Interpretability', 'Time Series', 'Model Agnostic', 'Axioms']
        
        methods_radar = {
            'SHAP': [0.9, 0.3, 0.85, 0.5, 1.0, 0.95],
            'LIME': [0.7, 0.7, 0.9, 0.3, 1.0, 0.6],
            'LRP': [0.85, 0.9, 0.75, 0.4, 0.0, 0.85],
            'TFT/Attention': [0.95, 1.0, 0.8, 0.95, 0.0, 0.5]
        }
        
        fig_radar = go.Figure()
        
        colors_radar = ['#3b82f6', '#22c55e', '#f59e0b', '#a855f7']
        
        for i, (method, values) in enumerate(methods_radar.items()):
            fig_radar.add_trace(go.Scatterpolar(
                r=values + [values[0]],
                theta=categories + [categories[0]],
                fill='toself',
                fillcolor=f'rgba({int(colors_radar[i][1:3], 16)}, {int(colors_radar[i][3:5], 16)}, {int(colors_radar[i][5:7], 16)}, 0.2)',
                line=dict(color=colors_radar[i], width=2),
                name=method
            ))
        
        fig_radar.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 1])),
            height=400,
            paper_bgcolor='rgba(0,0,0,0)',
            title="Method Comparison Radar"
        )
        
        st.plotly_chart(fig_radar, use_container_width=True)
    
    with col2:
        # Temporal methods comparison
        categories_temp = ['Lag Handling', 'Window Support', 'Efficiency', 'Interpretability', 'Flexibility']
        
        temporal_methods = {
            'Standard SHAP': [0.3, 0.2, 0.3, 0.6, 0.9],
            'Vector SHAP': [0.9, 0.4, 0.7, 0.85, 0.6],
            'WindowSHAP': [0.7, 0.95, 0.6, 0.9, 0.8],
            'Dynamic WindowSHAP': [0.8, 0.95, 0.5, 0.85, 0.95]
        }
        
        fig_radar2 = go.Figure()
        
        colors_temp = ['#94a3b8', '#f59e0b', '#ec4899', '#06b6d4']
        
        for i, (method, values) in enumerate(temporal_methods.items()):
            fig_radar2.add_trace(go.Scatterpolar(
                r=values + [values[0]],
                theta=categories_temp + [categories_temp[0]],
                fill='toself',
                fillcolor=f'rgba({int(colors_temp[i][1:3], 16)}, {int(colors_temp[i][3:5], 16)}, {int(colors_temp[i][5:7], 16)}, 0.2)',
                line=dict(color=colors_temp[i], width=2),
                name=method
            ))
        
        fig_radar2.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 1])),
            height=400,
            paper_bgcolor='rgba(0,0,0,0)',
            title="Temporal Methods Comparison"
        )
        
        st.plotly_chart(fig_radar2, use_container_width=True)
    
    # Pros and Cons summary
    st.markdown("### ✅❌ Strengths & Weaknesses / نقاط القوة والضعف")
    
    pros_cons = {
        'Method': ['SHAP', 'LIME', 'LRP', 'ALE', 'Vector SHAP', 'TFT'],
        'Strengths': [
            'Theoretical guarantees, global & local',
            'Model agnostic, intuitive',
            'Fast, conservation property',
            'Handles correlations, no extrapolation',
            'Reduces dimensionality, coherent groups',
            'Built-in, no post-hoc computation'
        ],
        'Weaknesses': [
            'Computationally expensive (2^n)',
            'Unstable for time series',
            'Neural networks only',
            'Global only, less intuitive',
            'Requires domain knowledge for grouping',
            'Transformer architecture only'
        ],
        'Best For': [
            'Tabular data, feature selection',
            'Quick local explanations',
            'Deep learning models',
            'Correlated economic variables',
            'Multivariate time series',
            'Multi-horizon forecasting'
        ]
    }
    
    df_pros = pd.DataFrame(pros_cons)
    
    for _, row in df_pros.iterrows():
        col1, col2, col3, col4 = st.columns([1, 2, 2, 2])
        with col1:
            st.markdown(f"**{row['Method']}**")
        with col2:
            st.markdown(f"✅ {row['Strengths']}")
        with col3:
            st.markdown(f"❌ {row['Weaknesses']}")
        with col4:
            st.markdown(f"🎯 {row['Best For']}")
        st.markdown("---")

with tab3:
    st.markdown("## 🎯 Method Selection Guide / دليل اختيار الطريقة")
    
    st.markdown("""
    <div class="recommendation-card">
        <h4>🤔 How to Choose? / كيف تختار؟</h4>
        <p class="english-text">
            The right XAI method depends on your <strong>model type</strong>, 
            <strong>data characteristics</strong>, and <strong>explanation goals</strong>.
        </p>
        <p class="arabic-text">
            تعتمد طريقة XAI الصحيحة على <strong>نوع النموذج</strong>، 
            <strong>خصائص البيانات</strong>، و<strong>أهداف التفسير</strong>.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Decision tree flowchart
    st.markdown("### 🔀 Decision Flowchart / مخطط القرار")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        fig_flow = go.Figure()
        
        # Decision nodes
        nodes_flow = [
            ('Is it Time Series?', 0.5, 1.0, '#667eea'),
            ('Use Temporal\nAdaptations', 0.2, 0.75, '#f59e0b'),
            ('Standard\nMethods OK', 0.8, 0.75, '#22c55e'),
            ('Need Causal\nInterpretation?', 0.2, 0.5, '#f59e0b'),
            ('Model Type?', 0.8, 0.5, '#22c55e'),
            ('Causal SHAP\n+ DAG', 0.05, 0.25, '#ef4444'),
            ('Vector/Window\nSHAP', 0.35, 0.25, '#f59e0b'),
            ('Transformer?', 0.65, 0.25, '#a855f7'),
            ('Tree-based?', 0.95, 0.25, '#22c55e'),
            ('TFT/Attention', 0.55, 0.0, '#a855f7'),
            ('SHAP/LRP', 0.75, 0.0, '#3b82f6'),
            ('Tree SHAP', 0.95, 0.0, '#22c55e')
        ]
        
        for name, x, y, color in nodes_flow:
            fig_flow.add_shape(
                type="rect",
                x0=x-0.12, x1=x+0.12, y0=y-0.08, y1=y+0.08,
                fillcolor=color,
                opacity=0.3,
                line=dict(color=color, width=2)
            )
            fig_flow.add_annotation(
                x=x, y=y, text=name,
                showarrow=False,
                font=dict(size=9)
            )
        
        # Edges with labels
        edges_flow = [
            (0.5, 0.92, 0.2, 0.83, 'Yes'),
            (0.5, 0.92, 0.8, 0.83, 'No'),
            (0.2, 0.67, 0.2, 0.58, ''),
            (0.8, 0.67, 0.8, 0.58, ''),
            (0.2, 0.42, 0.05, 0.33, 'Yes'),
            (0.2, 0.42, 0.35, 0.33, 'No'),
            (0.8, 0.42, 0.65, 0.33, 'Yes'),
            (0.8, 0.42, 0.95, 0.33, 'No'),
            (0.65, 0.17, 0.55, 0.08, 'Yes'),
            (0.65, 0.17, 0.75, 0.08, 'No'),
            (0.95, 0.17, 0.95, 0.08, 'Yes')
        ]
        
        for x0, y0, x1, y1, label in edges_flow:
            fig_flow.add_annotation(
                x=x1, y=y1, ax=x0, ay=y0,
                xref="x", yref="y", axref="x", ayref="y",
                showarrow=True, arrowhead=2, arrowsize=1,
                arrowwidth=1.5, arrowcolor='#6b7280'
            )
            if label:
                fig_flow.add_annotation(
                    x=(x0+x1)/2 + 0.03, y=(y0+y1)/2,
                    text=label, showarrow=False,
                    font=dict(size=8, color='#6b7280')
                )
        
        fig_flow.update_layout(
            height=500,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='#fafafa',
            xaxis=dict(visible=False, range=[-0.05, 1.1]),
            yaxis=dict(visible=False, range=[-0.15, 1.1])
        )
        
        st.plotly_chart(fig_flow, use_container_width=True)
    
    with col2:
        st.markdown("""
        <div class="category-propagation">
            <h4>📋 Quick Reference</h4>
            <p><strong>Time Series + Lags:</strong><br>→ Vector SHAP</p>
            <p><strong>Time Series + Windows:</strong><br>→ WindowSHAP</p>
            <p><strong>Need Causality:</strong><br>→ Causal SHAP + DAG</p>
            <p><strong>Transformer Model:</strong><br>→ TFT / Attention</p>
            <p><strong>Tree Ensemble:</strong><br>→ Tree SHAP</p>
            <p><strong>Any Model + Speed:</strong><br>→ LIME or ALE</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="category-propagation arabic-text">
            <h4>📋 مرجع سريع</h4>
            <p><strong>سلسلة زمنية + فترات تأخير:</strong><br>← Vector SHAP</p>
            <p><strong>سلسلة زمنية + نوافذ:</strong><br>← WindowSHAP</p>
            <p><strong>الحاجة للسببية:</strong><br>← SHAP السببي + DAG</p>
            <p><strong>نموذج محول:</strong><br>← TFT / الانتباه</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Use case recommendations
    st.markdown("### 💼 Recommendations by Use Case / توصيات حسب الاستخدام")
    
    use_cases = [
        {
            'Case': '🏦 Credit Scoring',
            'الحالة': 'تصنيف الائتمان',
            'Recommended': 'SHAP (Kernel or Tree)',
            'Why': 'Regulatory compliance requires global + local explanations'
        },
        {
            'Case': '📈 GDP Forecasting',
            'الحالة': 'التنبؤ بالناتج المحلي',
            'Recommended': 'Vector SHAP or TFT',
            'Why': 'Handles multivariate time series with proper lag attribution'
        },
        {
            'Case': '💹 Stock Prediction',
            'الحالة': 'التنبؤ بالأسهم',
            'Recommended': 'WindowSHAP + Regime Detection',
            'Why': 'Captures temporal patterns and regime changes'
        },
        {
            'Case': '🏛️ Policy Evaluation',
            'الحالة': 'تقييم السياسات',
            'Recommended': 'Causal SHAP + Counterfactuals',
            'Why': 'Requires causal interpretation for policy impact'
        },
        {
            'Case': '⚡ Real-time Systems',
            'الحالة': 'الأنظمة الفورية',
            'Recommended': 'TFT Attention or LRP',
            'Why': 'Built-in explanations with no post-hoc overhead'
        },
        {
            'Case': '🔍 Anomaly Detection',
            'الحالة': 'كشف الشذوذ',
            'Recommended': 'ALE + Anchors',
            'Why': 'Global patterns + rule-based alerts'
        }
    ]
    
    for uc in use_cases:
        col1, col2, col3, col4 = st.columns([1.5, 1.5, 2, 3])
        with col1:
            st.markdown(f"**{uc['Case']}**")
        with col2:
            st.markdown(f"*{uc['الحالة']}*")
        with col3:
            st.markdown(f"🎯 {uc['Recommended']}")
        with col4:
            st.markdown(f"💡 {uc['Why']}")
        st.markdown("---")

with tab4:
    st.markdown("## 📚 Conclusion & Future Directions / الخلاصة والاتجاهات المستقبلية")
    
    st.markdown("""
    <div class="conclusion-card">
        <h3>🎯 Main Takeaways / النتائج الرئيسية</h3>
        <p class="english-text">
            This guide has covered the landscape of <strong>Explainable AI for Economics</strong>, 
            from foundational methods to cutting-edge temporal adaptations.
        </p>
        <p class="arabic-text">
            غطى هذا الدليل مشهد <strong>الذكاء الاصطناعي القابل للتفسير في الاقتصاد</strong>، 
            من الطرق الأساسية إلى التكيفات الزمنية المتقدمة.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="category-propagation">
            <h4>✅ Key Lessons / الدروس الرئيسية</h4>
            <ol class="english-text">
                <li><strong>No one-size-fits-all:</strong> Method choice depends on context</li>
                <li><strong>Time series need special care:</strong> Standard methods break temporal structure</li>
                <li><strong>Correlation ≠ Causation:</strong> Causal XAI bridges this gap</li>
                <li><strong>Regimes matter:</strong> Global explanations can mislead</li>
                <li><strong>Intrinsic > Post-hoc:</strong> When possible, use built-in interpretability</li>
                <li><strong>Validate explanations:</strong> Domain expertise remains essential</li>
            </ol>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="category-propagation arabic-text">
            <h4>✅ الدروس الرئيسية</h4>
            <ol>
                <li><strong>لا يوجد حل واحد للجميع:</strong> اختيار الطريقة يعتمد على السياق</li>
                <li><strong>السلاسل الزمنية تحتاج عناية خاصة:</strong> الطرق القياسية تكسر البنية الزمنية</li>
                <li><strong>الارتباط ≠ السببية:</strong> XAI السببي يسد هذه الفجوة</li>
                <li><strong>الأنظمة مهمة:</strong> التفسيرات العالمية قد تضلل</li>
                <li><strong>الجوهري > اللاحق:</strong> عند الإمكان، استخدم قابلية التفسير المدمجة</li>
                <li><strong>تحقق من التفسيرات:</strong> الخبرة المجالية تظل أساسية</li>
            </ol>
        </div>
        """, unsafe_allow_html=True)
    
    # Future directions
    st.markdown("### 🔮 Future Research Directions / اتجاهات البحث المستقبلية")
    
    future_topics = [
        ('🧬 Foundation Models', 'Explaining LLMs and large economic models', 'تفسير نماذج اللغة الكبيرة'),
        ('🌐 Federated XAI', 'Privacy-preserving explanations', 'تفسيرات تحافظ على الخصوصية'),
        ('⚡ Real-time XAI', 'Streaming explanations for HFT', 'تفسيرات فورية للتداول العالي التردد'),
        ('🔗 Causal Discovery', 'Learning DAGs from data automatically', 'تعلم الرسوم البيانية السببية تلقائياً'),
        ('🎭 Counterfactual Generation', 'Realistic economic scenarios', 'سيناريوهات اقتصادية واقعية'),
        ('📊 Uncertainty Quantification', 'Confidence in explanations', 'الثقة في التفسيرات')
    ]
    
    cols = st.columns(3)
    for i, (topic, desc_en, desc_ar) in enumerate(future_topics):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="recommendation-card">
                <h5>{topic}</h5>
                <p class="english-text" style="font-size: 0.9rem;">{desc_en}</p>
                <p class="arabic-text" style="font-size: 0.9rem;">{desc_ar}</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Final summary visualization
    st.markdown("### 📊 XAI Journey Summary / ملخص رحلة XAI")
    
    # Timeline of methods covered
    fig_timeline = go.Figure()
    
    chapters = [
        (1, 'Propagation\nLRP, IG', '#3b82f6'),
        (2, 'SHAP\nGame Theory', '#22c55e'),
        (3, 'LIME & ALE\nLocal & Global', '#f59e0b'),
        (4, 'Vector &\nWindow SHAP', '#ec4899'),
        (5, 'Causal\nXAI', '#ef4444'),
        (6, 'Counterfactuals\nPolicy', '#8b5cf6'),
        (7, 'Regime\nDetection', '#06b6d4'),
        (8, 'Transformers\nAttention', '#14b8a6'),
        (9, 'Comparison\n& Conclusion', '#667eea')
    ]
    
    for ch, name, color in chapters:
        fig_timeline.add_trace(go.Scatter(
            x=[ch], y=[1],
            mode='markers+text',
            marker=dict(size=50, color=color, opacity=0.8),
            text=[f'Ch.{ch}'],
            textposition='middle center',
            textfont=dict(color='white', size=12),
            hovertemplate=name.replace('\n', ' '),
            showlegend=False
        ))
        fig_timeline.add_annotation(
            x=ch, y=0.6,
            text=name,
            showarrow=False,
            font=dict(size=10),
            align='center'
        )
    
    # Connecting line
    fig_timeline.add_trace(go.Scatter(
        x=list(range(1, 10)),
        y=[1] * 9,
        mode='lines',
        line=dict(color='#cbd5e1', width=3, dash='dot'),
        showlegend=False
    ))
    
    fig_timeline.update_layout(
        height=200,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(visible=False, range=[0, 10]),
        yaxis=dict(visible=False, range=[0.3, 1.3]),
        margin=dict(l=20, r=20, t=20, b=20)
    )
    
    st.plotly_chart(fig_timeline, use_container_width=True)
    
    # Closing message
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%); 
                padding: 2rem; border-radius: 15px; text-align: center; color: white; margin-top: 2rem;">
        <h2 style="margin: 0;">🎓 Thank You for Reading!</h2>
        <h3 class="arabic-text" style="margin: 0.5rem 0;">شكراً لقراءتكم!</h3>
        <p style="margin-top: 1rem; opacity: 0.95;">
            This guide provides a foundation for applying XAI in economic research and practice.
            The field continues to evolve rapidly — stay curious and keep learning!
        </p>
        <p class="arabic-text" style="opacity: 0.95;">
            يوفر هذا الدليل أساساً لتطبيق XAI في البحث والممارسة الاقتصادية.
            يستمر المجال في التطور السريع — ابقَ فضولياً واستمر في التعلم!
        </p>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
            border-radius: 10px; color: white;">
    <p style="margin: 0;">📚 Prepared by <strong>Dr. Merwan Roudan</strong> | من إعداد <strong>د. مروان رودان</strong></p>
    <p style="margin: 0.5rem 0 0 0; opacity: 0.9; font-size: 0.9rem;">
        XAI for Economics: Comprehensive Guide | الذكاء الاصطناعي القابل للتفسير في الاقتصاد: دليل شامل
    </p>
    <p style="margin: 0.5rem 0 0 0; opacity: 0.8; font-size: 0.8rem;">
        Based on: García-García et al. - Explainable AI for Economic Time Series
    </p>
</div>
""", unsafe_allow_html=True)
