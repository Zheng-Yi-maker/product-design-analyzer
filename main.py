# 产品设计痛点分析助手 
import streamlit as st
import json
import time
from datetime import datetime

# 设置页面
st.set_page_config(
    page_title="产品设计智能分析平台",
    page_icon="🔍",
    layout="wide"
)

# 显示标题
st.title("🔍 产品设计痛点智能分析平台")
st.markdown("基于本地智能算法的用户评论分析与设计优化建议系统")

# 初始化会话状态
if 'analysis_history' not in st.session_state:
    st.session_state.analysis_history = []

# 增强的分析函数
def enhanced_analyze_comments(comments):
    """增强版智能分析评论"""
    
    problems = {
        "功能问题": [],
        "外观问题": [], 
        "使用体验": [],
        "质量可靠性": [],
        "改进建议": []
    }
    
    # 详细的关键词映射
    keyword_analysis = {
        "功能问题": {
            "电池": "电池续航需要优化，建议提升电池容量或优化功耗管理",
            "续航": "续航表现不佳，需要改进电源管理系统",
            "充电": "充电功能相关，建议优化充电效率或安全性",
            "卡顿": "系统流畅度问题，需要性能优化",
            "死机": "系统稳定性问题，建议加强错误处理机制",
            "闪退": "应用程序稳定性需要提升",
            "系统": "操作系统或软件功能需要改进",
            "性能": "整体性能表现需要优化"
        },
        "外观问题": {
            "外观": "外观设计相关反馈",
            "漂亮": "外观美观度正面评价",
            "颜色": "颜色设计相关建议",
            "材质": "材质选择和质感需要优化",
            "重量": "产品重量影响便携性",
            "厚重": "产品厚度或重量需要优化",
            "机身": "机身设计相关反馈"
        },
        "使用体验": {
            "操作": "操作便捷性需要改进",
            "使用": "使用体验相关反馈",
            "体验": "整体用户体验需要优化",
            "方便": "便捷性相关建议",
            "复杂": "操作复杂度需要简化",
            "学习": "学习成本需要降低",
            "流畅": "操作流畅度需要保持或提升",
            "噪点": "图像质量需要优化"
        },
        "质量可靠性": {
            "质量": "产品质量需要提升",
            "耐用": "产品耐用性需要加强",
            "发热": "散热性能需要改进",
            "故障": "产品可靠性需要提升",
            "安全": "安全性需要重点关注"
        }
    }
    
    comments_list = comments.split('\n')
    
    for comment in comments_list:
        comment = comment.strip()
        if not comment:
            continue
            
        # 详细分析每个评论
        analyzed = False
        for category, keywords in keyword_analysis.items():
            for keyword, suggestion in keywords.items():
                if keyword in comment:
                    problems[category].append(f"{comment} - {suggestion}")
                    analyzed = True
                    break
            if analyzed:
                break
                
        # 如果没匹配到关键词，生成智能建议
        if not analyzed and comment:
            problems["改进建议"].append(f"针对'{comment}'，建议进行用户调研和产品测试")
    
    # 生成改进建议
    generate_improvement_suggestions(problems, len(comments_list))
    
    return problems

def generate_improvement_suggestions(problems, comment_count):
    """生成智能改进建议"""
    suggestions = []
    
    if problems["功能问题"]:
        suggestions.extend([
            "优化系统性能，提升运行流畅度",
            "改进电池管理系统，延长续航时间",
            "加强软件稳定性测试和错误处理"
        ])
    
    if problems["外观问题"]:
        suggestions.extend([
            "重新评估产品的人体工学设计",
            "优化材质选择和重量平衡",
            "改进外观美观度和实用性的结合"
        ])
    
    if problems["使用体验"]:
        suggestions.extend([
            "简化操作流程，降低用户学习成本",
            "优化用户界面和交互设计",
            "提升整体用户体验和满意度"
        ])
    
    if problems["质量可靠性"]:
        suggestions.extend([
            "加强产品质量控制和测试标准",
            "改进散热性能和安全防护",
            "提升产品耐用性和长期稳定性"
        ])
    
    # 通用建议
    suggestions.extend([
        "建立用户反馈快速响应和处理机制",
        "定期进行用户体验测试和调研",
        "持续收集和分析用户使用数据以指导产品迭代"
    ])
    
    problems["改进建议"].extend(suggestions[:5])

# 统计显示函数
def show_statistics(analysis_result, comment_count):
    """显示统计信息"""
    
    st.subheader("📈 分析统计信息")
    
    # 使用columns创建统计布局
    col1, col2, col3 = st.columns(3)
    
    total_problems = sum(len(issues) for issues in analysis_result.values())
    
    with col1:
        st.info(f"**分析评论数**\n\n# {comment_count}条")
    
    with col2:
        st.info(f"**发现问题总数**\n\n# {total_problems}个")
    
    with col3:
        if total_problems > 0:
            main_issue = max(analysis_result.items(), key=lambda x: len(x[1]))[0]
            st.info(f"**主要问题类型**\n\n# {main_issue}")
        else:
            st.info(f"**主要问题类型**\n\n# 无")
    
    # 问题分布详情
    st.subheader("📋 问题分类统计")
    
    stats_col1, stats_col2 = st.columns(2)
    
    with stats_col1:
        st.write("**功能问题:**", len(analysis_result["功能问题"]), "个")
        st.write("**外观问题:**", len(analysis_result["外观问题"]), "个")
    
    with stats_col2:
        st.write("**使用体验:**", len(analysis_result["使用体验"]), "个")
        st.write("**质量可靠性:**", len(analysis_result["质量可靠性"]), "个")
    
    st.write("**改进建议:**", len(analysis_result["改进建议"]), "条")

# 导出报告函数
def create_report(comments, analysis_result, comment_count):
    """生成详细分析报告"""
    report = {
        "报告信息": {
            "生成时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "分析评论数量": comment_count,
            "识别问题总数": sum(len(issues) for issues in analysis_result.values())
        },
        "原始评论": comments.split('\n'),
        "详细分析结果": analysis_result,
        "问题统计": {
            category: len(issues) for category, issues in analysis_result.items()
        },
        "主要发现": [
            f"共发现{len(analysis_result['功能问题'])}个功能相关问题",
            f"共发现{len(analysis_result['外观问题'])}个外观设计问题", 
            f"共发现{len(analysis_result['使用体验'])}个使用体验问题",
            f"共发现{len(analysis_result['质量可靠性'])}个质量可靠性问题",
            f"生成{len(analysis_result['改进建议'])}条改进建议"
        ]
    }
    return report

# 主程序界面
def main():
    # 侧边栏 - 系统信息
    st.sidebar.header("📊 系统信息")
    st.sidebar.info("""
    **系统特性：**
    - 🚀 本地智能分析
    - 📊 实时统计
    - 💾 报告导出
    - 🔍 多维度分析
    - ⚡ 快速响应
    """)
    
    # 主界面
    st.header("📁 用户评论分析")
    
    # 示例评论
    example_comments = """手机电池续航太短，一天要充电三次
外观设计很漂亮，但是机身太重不方便携带
系统运行经常卡顿，希望优化软件性能
拍照效果很好，但夜晚拍照噪点太多影响画质
充电速度很快，但是充电器发热严重有安全隐患
屏幕显示效果很棒，色彩鲜艳逼真
操作系统很流畅，用户体验很好"""
    
    # 输入区域
    manual_input = st.text_area(
        "输入用户评论（每行一条）", 
        value=example_comments, 
        height=200,
        placeholder="请输入用户评论，每行一条..."
    )
    
    # 分析按钮
    if st.button("🚀 开始智能分析", type="primary", use_container_width=True):
        if not manual_input.strip():
            st.error("📝 请输入评论内容")
            return
            
        with st.spinner("🔍 正在执行深度分析，请稍候..."):
            # 模拟分析进度
            progress_bar = st.progress(0)
            for i in range(100):
                time.sleep(0.01)
                progress_bar.progress(i + 1)
            
            # 调用增强分析函数
            analysis_result = enhanced_analyze_comments(manual_input)
            comment_count = len([c for c in manual_input.split('\n') if c.strip()])
            
            # 保存到历史记录
            analysis_record = {
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "comment_count": comment_count,
                "problem_count": sum(len(issues) for issues in analysis_result.values()),
                "results": analysis_result
            }
            st.session_state.analysis_history.append(analysis_record)
            
            # 显示分析结果
            st.header("📊 智能分析结果")
            st.success(f"✅ 分析完成！共分析 {comment_count} 条评论，识别出 {analysis_record['problem_count']} 个设计问题")
            
            # 显示统计信息
            show_statistics(analysis_result, comment_count)
            
            # 详细分析结果
            st.header("🔍 详细分析结果")
            
            col1, col2 = st.columns(2)
            
            with col1:
                if analysis_result["功能问题"]:
                    with st.expander("🔧 功能问题", expanded=True):
                        for i, issue in enumerate(analysis_result["功能问题"], 1):
                            st.write(f"{i}. {issue}")
                
                if analysis_result["外观问题"]:
                    with st.expander("🎨 外观问题", expanded=True):
                        for i, issue in enumerate(analysis_result["外观问题"], 1):
                            st.write(f"{i}. {issue}")
            
            with col2:
                if analysis_result["使用体验"]:
                    with st.expander("😊 使用体验", expanded=True):
                        for i, issue in enumerate(analysis_result["使用体验"], 1):
                            st.write(f"{i}. {issue}")
                
                if analysis_result["质量可靠性"]:
                    with st.expander("🛡️ 质量可靠性", expanded=True):
                        for i, issue in enumerate(analysis_result["质量可靠性"], 1):
                            st.write(f"{i}. {issue}")
            
            # 改进建议
            if analysis_result["改进建议"]:
                st.header("💡 改进建议")
                for i, suggestion in enumerate(analysis_result["改进建议"], 1):
                    st.info(f"{i}. {suggestion}")
            
            # 导出功能
            st.header("💾 导出分析报告")
            report = create_report(manual_input, analysis_result, comment_count)
            
            if st.button("📄 下载详细分析报告", use_container_width=True):
                st.download_button(
                    label="✅ 点击下载JSON格式报告",
                    data=json.dumps(report, ensure_ascii=False, indent=2),
                    file_name=f"设计分析报告_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                    mime="application/json",
                    use_container_width=True
                )
    
    # 历史记录
    if st.session_state.analysis_history:
        st.sidebar.header("📋 分析历史")
        for i, record in enumerate(reversed(st.session_state.analysis_history[-3:]), 1):
            st.sidebar.write(f"**记录 {i}**")
            st.sidebar.write(f"时间: {record['timestamp']}")
            st.sidebar.write(f"评论: {record['comment_count']}条")
            st.sidebar.write(f"问题: {record['problem_count']}个")
            st.sidebar.write("---")
    
    # 使用说明
    with st.expander("📖 使用说明", expanded=False):
        st.markdown("""
        ### 🎯 系统功能说明
        
        **核心功能**：
        1. **智能评论分析** - 自动识别用户评论中的设计问题
        2. **多维度分类** - 按功能、外观、体验、质量等维度分析
        3. **改进建议生成** - 基于分析结果提供具体优化建议
        4. **报告导出** - 支持JSON格式详细报告下载
        
        **分析维度**：
        - 🔧 **功能问题**: 电池续航、系统性能、充电功能等
        - 🎨 **外观问题**: 外观设计、材质重量、颜色搭配等  
        - 😊 **使用体验**: 操作便捷性、学习成本、流畅度等
        - 🛡️ **质量可靠性**: 产品耐用性、安全性、稳定性等
        - 💡 **改进建议**: 具体的产品优化建议
        
        **使用方法**：
        1. 在文本框中输入用户评论（每行一条）
        2. 点击"开始智能分析"按钮
        3. 查看分析结果和统计信息
        4. 下载详细分析报告（可选）
        """)

if __name__ == "__main__":
    main()