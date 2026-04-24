"""
AI面试模拟练习器 - GUI主程序
"""
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import webbrowser
import os
import json
from datetime import datetime
from typing import Dict, List, Optional

from config import SCENARIOS, SCORE_DIMENSIONS, get_scenario_by_id
from simulator import InterviewSimulator


# ============================================================
# 颜色主题
# ============================================================
COLORS = {
    'primary': '#4A90D9',
    'success': '#52C41A',
    'warning': '#FAAD14',
    'danger': '#F5222D',
    'bg': '#F5F7FA',
    'card': '#FFFFFF',
    'text': '#333333',
    'text_secondary': '#666666',
    'border': '#E8E8E8',
    'highlight': '#E6F7FF',
}


# ============================================================
# 主应用类
# ============================================================
class InterviewSimulatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🎯 AI面试模拟练习器 v1.0")
        self.root.geometry("1100x750")
        self.root.configure(bg=COLORS['bg'])

        # 初始化模拟器
        self.simulator = InterviewSimulator("./data")

        # 当前状态
        self.current_session = None
        self.current_question = None
        self.current_question_index = 0
        self.total_questions = 0

        # 创建UI
        self._create_ui()

    def _create_ui(self):
        """创建UI"""
        # 标题栏
        header = tk.Frame(self.root, bg=COLORS['primary'], height=60)
        header.pack(fill='x')
        header.pack_propagate(False)

        tk.Label(header, text="🎯 AI面试模拟练习器",
                 font=("Microsoft YaHei", 20, "bold"),
                 bg=COLORS['primary'], fg='white').pack(pady=15)

        # 主容器
        main_container = tk.Frame(self.root, bg=COLORS['bg'])
        main_container.pack(fill='both', expand=True, padx=20, pady=20)

        # 左侧面板（场景选择/历史）
        left_panel = tk.Frame(main_container, bg=COLORS['card'],
                               width=320, height=650)
        left_panel.pack(side='left', fill='y', padx=(0, 20))
        left_panel.pack_propagate(False)

        # 右侧面板（主要内容）
        right_panel = tk.Frame(main_container, bg=COLORS['card'],
                                width=720, height=650)
        right_panel.pack(side='right', fill='both', expand=True)

        # 左侧内容
        self._create_left_panel(left_panel)

        # 右侧内容
        self._create_right_panel(right_panel)

    def _create_left_panel(self, parent):
        """左侧面板"""
        # 场景选择标题
        tk.Label(parent, text="📋 面试场景",
                 font=("Microsoft YaHei", 14, "bold"),
                 bg=COLORS['card'], fg=COLORS['text']).pack(pady=(20, 10))

        # 场景列表
        scenarios_frame = tk.Frame(parent, bg=COLORS['card'])
        scenarios_frame.pack(fill='x', padx=15)

        for scenario in SCENARIOS:
            btn = tk.Button(
                scenarios_frame,
                text=f"{scenario.icon} {scenario.name}",
                font=("Microsoft YaHei", 10),
                bg=COLORS['highlight'],
                fg=COLORS['text'],
                anchor='w',
                padx=15,
                pady=8,
                bd=0,
                cursor='hand2',
                command=lambda s=scenario: self._select_scenario(s)
            )
            btn.pack(fill='x', pady=3)

            # 鼠标悬停效果
            btn.bind("<Enter>", lambda e, b=btn: b.configure(bg='#D4EDFC'))
            btn.bind("<Leave>", lambda e, b=btn: b.configure(bg=COLORS['highlight']))

        # 分隔线
        ttk.Separator(parent, orient='horizontal').pack(fill='x', padx=15, pady=15)

        # 历史记录按钮
        tk.Label(parent, text="📚 历史记录",
                 font=("Microsoft YaHei", 14, "bold"),
                 bg=COLORS['card'], fg=COLORS['text']).pack(pady=(5, 10))

        self.history_btn = tk.Button(
            parent,
            text="📊 查看历史练习",
            font=("Microsoft YaHei", 11),
            bg=COLORS['success'],
            fg='white',
            padx=20,
            pady=8,
            bd=0,
            cursor='hand2',
            command=self._show_history
        )
        self.history_btn.pack(pady=5)

        # 演示数据按钮
        demo_btn = tk.Button(
            parent,
            text="🎭 演示数据",
            font=("Microsoft YaHei", 11),
            bg=COLORS['warning'],
            fg='white',
            padx=20,
            pady=8,
            bd=0,
            cursor='hand2',
            command=self._load_demo_data
        )
        demo_btn.pack(pady=5)

        # 帮助说明
        help_frame = tk.Frame(parent, bg='#FFF9E6', bd=1, relief='solid')
        help_frame.pack(fill='x', padx=15, pady=15)

        tk.Label(help_frame, text="💡 使用提示",
                 font=("Microsoft YaHei", 10, "bold"),
                 bg='#FFF9E6', fg='#856404').pack(pady=(10, 5))

        help_text = """1. 选择面试场景开始练习
2. 认真回答AI面试官问题
3. 提交后查看即时反馈
4. 完成练习获取完整报告
5. 根据建议持续改进"""
        tk.Label(help_frame, text=help_text,
                 font=("Microsoft YaHei", 9),
                 bg='#FFF9E6', fg='#856404',
                 justify='left').pack(padx=10, pady=(0, 10))

    def _create_right_panel(self, parent):
        """右侧面板"""
        # 顶部标签页
        self.notebook = ttk.Notebook(parent)
        self.notebook.pack(fill='both', expand=True)

        # Tab 1: 开始练习
        self.tab_start = tk.Frame(self.notebook, bg=COLORS['card'])
        self.notebook.add(self.tab_start, text="🎯 开始练习")

        # Tab 2: 练习中
        self.tab_practice = tk.Frame(self.notebook, bg=COLORS['card'])
        self.notebook.add(self.tab_practice, text="💬 面试进行中")

        # Tab 3: 练习报告
        self.tab_report = tk.Frame(self.notebook, bg=COLORS['card'])
        self.notebook.add(self.tab_report, text="📊 练习报告")

        # Tab 4: 历史记录
        self.tab_history = tk.Frame(self.notebook, bg=COLORS['card'])
        self.notebook.add(self.tab_history, text="📚 历史记录")

        # 初始化各Tab内容
        self._init_start_tab()
        self._init_practice_tab()
        self._init_report_tab()
        self._init_history_tab()

    def _init_start_tab(self):
        """初始化开始练习Tab"""
        frame = self.tab_start

        # 欢迎信息
        welcome = tk.Frame(frame, bg=COLORS['card'])
        welcome.pack(fill='both', expand=True, pady=50)

        tk.Label(welcome, text="🎯",
                 font=("Microsoft YaHei", 60),
                 bg=COLORS['card']).pack()

        tk.Label(welcome, text="欢迎使用AI面试模拟练习器",
                 font=("Microsoft YaHei", 18, "bold"),
                 bg=COLORS['card'], fg=COLORS['text']).pack(pady=10)

        tk.Label(welcome,
                 text="在左侧选择面试场景，开始你的模拟练习！\n\n"
                      "系统会根据你的回答进行实时评分，\n"
                      "并在最后生成详细的改进建议。",
                 font=("Microsoft YaHei", 12),
                 bg=COLORS['card'], fg=COLORS['text_secondary'],
                 justify='center').pack(pady=20)

        tk.Label(welcome,
                 text="💪 勤加练习，offer必来！",
                 font=("Microsoft YaHei", 14),
                 bg=COLORS['card'], fg=COLORS['success']).pack(pady=10)

    def _init_practice_tab(self):
        """初始化面试进行中Tab"""
        frame = self.tab_practice

        # 场景信息栏
        info_frame = tk.Frame(frame, bg='#E6F7FF', height=50)
        info_frame.pack(fill='x', padx=20, pady=(20, 10))
        info_frame.pack_propagate(False)

        self.scenario_label = tk.Label(
            info_frame, text="",
            font=("Microsoft YaHei", 12),
            bg='#E6F7FF', fg=COLORS['primary']
        )
        self.scenario_label.pack(pady=10)

        # 问题进度
        progress_frame = tk.Frame(frame, bg=COLORS['card'])
        progress_frame.pack(fill='x', padx=20, pady=10)

        self.progress_label = tk.Label(
            progress_frame, text="问题 0/0",
            font=("Microsoft YaHei", 11),
            bg=COLORS['card'], fg=COLORS['text_secondary']
        )
        self.progress_label.pack(anchor='w')

        self.progress_bar = ttk.Progressbar(
            progress_frame, length=650, mode='determinate'
        )
        self.progress_bar.pack(pady=5, fill='x')

        # 问题区域
        question_frame = tk.Frame(frame, bg=COLORS['card'])
        question_frame.pack(fill='both', expand=True, padx=20, pady=10)

        tk.Label(question_frame, text="👤 AI面试官提问：",
                 font=("Microsoft YaHei", 12, "bold"),
                 bg=COLORS['card'], fg=COLORS['text']).pack(anchor='w', pady=(10, 5))

        self.question_text = tk.Label(
            question_frame, text="",
            font=("Microsoft YaHei", 14),
            bg=COLORS['highlight'],
            fg=COLORS['text'],
            wraplength=650,
            justify='left',
            padx=15,
            pady=15
        )
        self.question_text.pack(fill='x', pady=(0, 15))

        # 回答区域
        tk.Label(question_frame, text="📝 你的回答：",
                 font=("Microsoft YaHei", 12, "bold"),
                 bg=COLORS['card'], fg=COLORS['text']).pack(anchor='w', pady=(10, 5))

        self.answer_text = scrolledtext.ScrolledText(
            question_frame,
            font=("Microsoft YaHei", 12),
            width=80,
            height=8,
            wrap='word',
            bd=2,
            relief='solid'
        )
        self.answer_text.pack(pady=(0, 10))

        # 按钮区域
        btn_frame = tk.Frame(frame, bg=COLORS['card'])
        btn_frame.pack(fill='x', padx=20, pady=15)

        self.submit_btn = tk.Button(
            btn_frame,
            text="📤 提交回答",
            font=("Microsoft YaHei", 12, "bold"),
            bg=COLORS['success'],
            fg='white',
            padx=30,
            pady=10,
            bd=0,
            cursor='hand2',
            command=self._submit_answer
        )
        self.submit_btn.pack(side='left', padx=5)

        self.next_btn = tk.Button(
            btn_frame,
            text="➡️ 下一题",
            font=("Microsoft YaHei", 12, "bold"),
            bg=COLORS['primary'],
            fg='white',
            padx=30,
            pady=10,
            bd=0,
            state='disabled',
            cursor='hand2',
            command=self._next_question
        )
        self.next_btn.pack(side='left', padx=5)

        self.finish_btn = tk.Button(
            btn_frame,
            text="🏁 完成面试",
            font=("Microsoft YaHei", 12, "bold"),
            bg=COLORS['warning'],
            fg='white',
            padx=30,
            pady=10,
            bd=0,
            state='disabled',
            cursor='hand2',
            command=self._finish_interview
        )
        self.finish_btn.pack(side='left', padx=5)

        # 反馈区域
        feedback_frame = tk.Frame(frame, bg='#FFF9E6', height=150)
        feedback_frame.pack(fill='x', padx=20, pady=10)
        feedback_frame.pack_propagate(False)

        tk.Label(feedback_frame, text="💡 即时反馈：",
                 font=("Microsoft YaHei", 11, "bold"),
                 bg='#FFF9E6', fg='#856404').pack(anchor='w', padx=15, pady=5)

        self.feedback_text = tk.Label(
            feedback_frame, text="提交回答后，这里会显示AI对你的评价...",
            font=("Microsoft YaHei", 10),
            bg='#FFF9E6', fg='#856404',
            wraplength=650,
            justify='left',
            padx=15
        )
        self.feedback_text.pack(fill='both', expand=True)

    def _init_report_tab(self):
        """初始化练习报告Tab"""
        frame = self.tab_report

        # 报告内容（可滚动）
        canvas = tk.Canvas(frame, bg=COLORS['card'], highlightthickness=0)
        scrollbar = ttk.Scrollbar(frame, orient='vertical', command=canvas.yview)
        self.report_content = tk.Frame(canvas, bg=COLORS['card'])

        self.report_content.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=self.report_content, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side='left', fill='both', expand=True, padx=20, pady=20)
        scrollbar.pack(side='right', fill='y')

        # 报告标题
        self.report_title = tk.Label(
            self.report_content, text="📊 练习报告",
            font=("Microsoft YaHei", 18, "bold"),
            bg=COLORS['card'], fg=COLORS['text']
        )
        self.report_title.pack(pady=(10, 20))

        # 总分显示
        self.report_score = tk.Label(
            self.report_content, text="",
            font=("Microsoft YaHei", 36, "bold"),
            bg=COLORS['card']
        )
        self.report_score.pack(pady=10)

        # 雷达图提示
        self.report_radar = tk.Label(
            self.report_content, text="",
            font=("Microsoft YaHei", 12),
            bg=COLORS['card'], fg=COLORS['text_secondary']
        )
        self.report_radar.pack(pady=5)

        # 维度详情容器
        self.dimensions_frame = tk.Frame(self.report_content, bg=COLORS['card'])
        self.dimensions_frame.pack(fill='x', pady=10)

        # 建议容器
        self.suggestions_frame = tk.Frame(self.report_content, bg=COLORS['card'])
        self.suggestions_frame.pack(fill='x', pady=10)

        # 操作按钮
        btn_frame = tk.Frame(self.report_content, bg=COLORS['card'])
        btn_frame.pack(pady=20)

        tk.Button(
            btn_frame,
            text="📋 导出HTML报告",
            font=("Microsoft YaHei", 11),
            bg=COLORS['primary'],
            fg='white',
            padx=20,
            pady=8,
            bd=0,
            cursor='hand2',
            command=self._export_html_report
        ).pack(side='left', padx=5)

        tk.Button(
            btn_frame,
            text="🔄 再来一次",
            font=("Microsoft YaHei", 11),
            bg=COLORS['success'],
            fg='white',
            padx=20,
            pady=8,
            bd=0,
            cursor='hand2',
            command=self._restart_interview
        ).pack(side='left', padx=5)

        tk.Button(
            btn_frame,
            text="📜 查看历史",
            font=("Microsoft YaHei", 11),
            bg=COLORS['warning'],
            fg='white',
            padx=20,
            pady=8,
            bd=0,
            cursor='hand2',
            command=self._show_history
        ).pack(side='left', padx=5)

    def _init_history_tab(self):
        """初始化历史记录Tab"""
        frame = self.tab_history

        tk.Label(frame, text="📚 历史练习记录",
                 font=("Microsoft YaHei", 16, "bold"),
                 bg=COLORS['card'], fg=COLORS['text']).pack(pady=20)

        # 历史列表容器
        list_frame = tk.Frame(frame, bg=COLORS['card'])
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)

        self.history_listbox = tk.Listbox(
            list_frame,
            font=("Microsoft YaHei", 11),
            height=20,
            bd=2,
            relief='solid',
            selectbackground=COLORS['primary'],
            selectforeground='white'
        )
        self.history_listbox.pack(fill='both', expand=True)
        self.history_listbox.bind('<Double-Button-1>', lambda e: self._view_history_detail())

        # 按钮
        btn_frame = tk.Frame(frame, bg=COLORS['card'])
        btn_frame.pack(pady=15)

        tk.Button(
            btn_frame,
            text="🔄 刷新",
            font=("Microsoft YaHei", 10),
            bg=COLORS['primary'],
            fg='white',
            padx=15,
            pady=5,
            bd=0,
            cursor='hand2',
            command=self._load_history
        ).pack(side='left', padx=5)

        tk.Button(
            btn_frame,
            text="🗑️ 删除",
            font=("Microsoft YaHei", 10),
            bg=COLORS['danger'],
            fg='white',
            padx=15,
            pady=5,
            bd=0,
            cursor='hand2',
            command=self._delete_history
        ).pack(side='left', padx=5)

        tk.Button(
            btn_frame,
            text="📋 详情",
            font=("Microsoft YaHei", 10),
            bg=COLORS['success'],
            fg='white',
            padx=15,
            pady=5,
            bd=0,
            cursor='hand2',
            command=self._view_history_detail
        ).pack(side='left', padx=5)

    def _select_scenario(self, scenario):
        """选择面试场景"""
        self.current_scenario = scenario

        # 更新场景标签
        info = f"{scenario.icon} {scenario.name} | 难度: {scenario.difficulty} | 约{scenario.question_count}题 | {scenario.time_limit}分钟"
        self.scenario_label.config(text=info)

        # 更新进度标签
        self.progress_label.config(text=f"问题 0/{scenario.question_count}")

        # 切换到练习Tab
        self.notebook.select(1)

        # 重置状态
        self._reset_practice_tab()

        # 开始新会话
        session, first_question = self.simulator.start_session(scenario.id)
        self.current_session = session
        self.current_question = first_question
        self.current_question_index = 0
        self.total_questions = scenario.question_count

        # 显示第一题
        if first_question:
            self.question_text.config(text=first_question.question)

        messagebox.showinfo("开始练习", f"面试场景：{scenario.name}\n\n"
                                      f"请认真阅读问题，在下方输入框中作答。\n"
                                      f"完成后点击「提交回答」获取反馈。")

    def _reset_practice_tab(self):
        """重置练习Tab"""
        self.answer_text.delete('1.0', 'end')
        self.feedback_text.config(text="提交回答后，这里会显示AI对你的评价...")
        self.submit_btn.config(state='normal')
        self.next_btn.config(state='disabled')
        self.finish_btn.config(state='disabled')
        self.progress_bar['value'] = 0

    def _submit_answer(self):
        """提交回答"""
        answer = self.answer_text.get('1.0', 'end').strip()

        if not answer:
            messagebox.showwarning("提示", "请先输入你的回答！")
            return

        if len(answer) < 20:
            messagebox.showwarning("提示", "回答太短了，请详细一些（至少20字）")
            return

        # 提交答案
        result = self.simulator.submit_answer(answer, self.current_question_index)

        # 更新反馈
        self._update_feedback(result)

        # 更新按钮状态
        self.submit_btn.config(state='disabled')

        # 检查是否最后一题
        if result['is_complete']:
            self.next_btn.config(state='disabled')
            self.finish_btn.config(state='normal')
        else:
            self.next_btn.config(state='normal')

        # 更新进度
        self._update_progress()

    def _update_feedback(self, result: Dict):
        """更新反馈显示"""
        scores = result['scores']
        feedback_lines = []

        for dim, score in scores.items():
            if dim in SCORE_DIMENSIONS:
                icon = SCORE_DIMENSIONS[dim].icon
                name = SCORE_DIMENSIONS[dim].name
                bar = "▓" * int(score / 10) + "░" * (10 - int(score / 10))
                level = "🌟" if score >= 85 else "👍" if score >= 70 else "💡" if score >= 55 else "❌"
                feedback_lines.append(f"{icon} {name} {level}: [{bar}] {score}分")

        self.feedback_text.config(text="即时评分：\n" + "\n".join(feedback_lines))

    def _next_question(self):
        """下一题"""
        self.current_question_index += 1

        # 获取下一题
        from config import get_questions_by_scenario
        questions = get_questions_by_scenario(self.current_scenario.id)
        if self.current_question_index < len(questions):
            self.current_question = questions[self.current_question_index]
            self.question_text.config(text=self.current_question.question)

        # 更新按钮和进度
        self._reset_practice_tab()
        self._update_progress()

    def _update_progress(self):
        """更新进度"""
        progress = (self.current_question_index + 1) / self.total_questions * 100
        self.progress_bar['value'] = progress
        self.progress_label.config(
            text=f"问题 {self.current_question_index + 1}/{self.total_questions}"
        )

    def _finish_interview(self):
        """完成面试"""
        if messagebox.askyesno("确认", "确定要完成面试吗？"):
            # 生成报告
            report = self.simulator.complete_session()

            # 显示报告
            self._show_report(report)

            # 切换到报告Tab
            self.notebook.select(2)

    def _show_report(self, report: Dict):
        """显示报告"""
        # 清除旧的维度显示
        for widget in self.dimensions_frame.winfo_children():
            widget.destroy()
        for widget in self.suggestions_frame.winfo_children():
            widget.destroy()

        # 总分
        score = report['session']['overall_score']
        color = COLORS['success'] if score >= 80 else COLORS['warning'] if score >= 60 else COLORS['danger']
        self.report_score.config(text=f"🎯 {score}分", fg=color)

        # 雷达图提示
        self.report_radar.config(
            text=f"📊 {self.current_scenario.name} | "
                 f"答卷{len(report['session']['answers'])}题 | "
                 f"时间: {self._calculate_duration(report['session'])}"
        )

        # 维度详情
        tk.Label(self.dimensions_frame, text="📈 五维分析",
                 font=("Microsoft YaHei", 13, "bold"),
                 bg=COLORS['card'], fg=COLORS['text']).pack(pady=(10, 5))

        dimensions = report['dimension_breakdown']
        for dim in dimensions:
            dim_frame = tk.Frame(self.dimensions_frame, bg=COLORS['card'])
            dim_frame.pack(fill='x', pady=2)

            # 维度名称和得分
            bar = "█" * int(dim['score'] / 10) + "░" * (10 - int(dim['score'] / 10))
            score_color = COLORS['success'] if dim['score'] >= 80 else COLORS['warning'] if dim['score'] >= 60 else COLORS['danger']

            text = f"{dim['icon']} {dim['name']:<8} [{bar}] {dim['score']}分"
            tk.Label(dim_frame, text=text,
                     font=("Consolas", 10),
                     bg=COLORS['card'], fg=score_color,
                     anchor='w').pack(fill='x', padx=20)

            # 反馈
            tk.Label(dim_frame, text=f"    └ {dim['feedback']}",
                     font=("Microsoft YaHei", 9),
                     bg=COLORS['card'], fg=COLORS['text_secondary'],
                     anchor='w').pack(fill='x', padx=20)

        # 改进建议
        tk.Label(self.suggestions_frame, text="💡 改进建议",
                 font=("Microsoft YaHei", 13, "bold"),
                 bg=COLORS['card'], fg=COLORS['text']).pack(pady=(15, 5))

        for tip in report['improvement_tips']:
            tk.Label(self.suggestions_frame, text=f"• {tip}",
                     font=("Microsoft YaHei", 10),
                     bg=COLORS['card'], fg='#856404',
                     anchor='w').pack(fill='x', padx=20, pady=2)

    def _calculate_duration(self, session: Dict) -> str:
        """计算面试时长"""
        start = datetime.fromisoformat(session['start_time'])
        end = datetime.fromisoformat(session['end_time'])
        duration = (end - start).seconds
        return f"{duration // 60}分{duration % 60}秒"

    def _export_html_report(self):
        """导出HTML报告"""
        if not self.simulator.current_session:
            messagebox.showwarning("提示", "请先完成一次面试练习")
            return

        # 生成HTML
        html_content = self._generate_html_report()

        # 保存文件
        filename = filedialog.asksaveasfilename(
            defaultextension=".html",
            filetypes=[("HTML文件", "*.html")],
            initialfile=f"面试报告_{datetime.now().strftime('%Y%m%d%H%M')}.html"
        )

        if filename:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(html_content)
            messagebox.showinfo("成功", f"报告已导出：\n{filename}")

            # 询问是否打开
            if messagebox.askyesno("打开", "是否在浏览器中打开报告？"):
                webbrowser.open(f'file://{os.path.abspath(filename)}')

    def _generate_html_report(self) -> str:
        """生成HTML报告"""
        session = self.simulator.current_session
        scenario = get_scenario_by_id(session.scenario_id)

        # 获取改进建议
        from simulator import TextAnalyzer
        analyzer = TextAnalyzer()
        tips = analyzer.get_improvement_tips(session.scores)

        html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <title>AI面试练习报告</title>
    <style>
        body {{ font-family: "Microsoft YaHei", background: #f5f7fa; padding: 20px; }}
        .container {{ max-width: 800px; margin: 0 auto; background: white; border-radius: 10px; padding: 30px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        h1 {{ color: #4A90D9; text-align: center; }}
        .score {{ text-align: center; font-size: 48px; font-weight: bold; margin: 20px 0; }}
        .dimension {{ margin: 15px 0; padding: 10px; background: #f9f9f9; border-radius: 5px; }}
        .tip {{ color: #856404; padding: 5px 0; }}
        .footer {{ text-align: center; color: #999; margin-top: 30px; font-size: 12px; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🎯 AI面试练习报告</h1>
        <div class="score">{session.overall_score}分</div>
        <p style="text-align:center">📋 {scenario.icon} {scenario.name} | 📅 {datetime.now().strftime('%Y-%m-%d')}</p>

        <h2>📊 五维分析</h2>
"""

        for dim_id, score in session.scores.items():
            if dim_id in SCORE_DIMENSIONS:
                dim = SCORE_DIMENSIONS[dim_id]
                bar = "█" * int(score / 10) + "░" * (10 - int(score / 10))
                html += f"""
        <div class="dimension">
            <strong>{dim.icon} {dim.name}</strong>: [{bar}] {score}分<br>
            <small>{dim.description}</small>
        </div>
"""

        html += """
        <h2>💡 改进建议</h2>
"""
        for tip in tips:
            html += f'<p class="tip">• {tip}</p>\n'

        html += f"""
        <div class="footer">
            由 AI面试模拟练习器 自动生成 | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        </div>
    </div>
</body>
</html>"""
        return html

    def _restart_interview(self):
        """重新开始面试"""
        if self.current_scenario:
            self._select_scenario(self.current_scenario)

    def _show_history(self):
        """显示历史记录"""
        self.notebook.select(3)
        self._load_history()

    def _load_history(self):
        """加载历史记录"""
        self.history_listbox.delete(0, 'end')

        # 加载演示数据
        demos = self.simulator.load_demo_data()
        sessions = self.simulator.load_sessions()

        all_sessions = []
        for s in demos:
            all_sessions.append(('demo', s))
        for s in sessions:
            all_sessions.append(('real', s))

        self.all_sessions = all_sessions

        for i, (src, session) in enumerate(all_sessions):
            scenario = get_scenario_by_id(session.get('scenario', 'new_hire'))
            score = session.get('overall_score', 0)
            date = session.get('date', session.get('start_time', '')[:10])
            tag = "🎭" if src == 'demo' else "📝"

            self.history_listbox.insert('end',
                f"{tag} {scenario.icon} {scenario.name} | {score}分 | {date}")

    def _view_history_detail(self):
        """查看历史详情"""
        selection = self.history_listbox.curselection()
        if not selection:
            messagebox.showwarning("提示", "请先选择一条记录")
            return

        idx = selection[0]
        src, session = self.all_sessions[idx]

        # 切换到报告Tab并显示
        self.notebook.select(2)

        # 清除旧显示
        for widget in self.dimensions_frame.winfo_children():
            widget.destroy()
        for widget in self.suggestions_frame.winfo_children():
            widget.destroy()

        # 显示总分
        score = session.get('overall_score', 0)
        color = COLORS['success'] if score >= 80 else COLORS['warning'] if score >= 60 else COLORS['danger']
        self.report_score.config(text=f"🎯 {score}分", fg=color)

        # 显示维度
        scores = session.get('scores', {})
        tk.Label(self.dimensions_frame, text="📈 五维分析",
                 font=("Microsoft YaHei", 13, "bold"),
                 bg=COLORS['card'], fg=COLORS['text']).pack(pady=(10, 5))

        for dim_id, dim_score in scores.items():
            if dim_id in SCORE_DIMENSIONS:
                dim = SCORE_DIMENSIONS[dim_id]
                bar = "█" * int(dim_score / 10) + "░" * (10 - int(dim_score / 10))
                score_color = COLORS['success'] if dim_score >= 80 else COLORS['warning'] if dim_score >= 60 else COLORS['danger']

                text = f"{dim.icon} {dim.name:<8} [{bar}] {dim_score}分"
                tk.Label(self.dimensions_frame, text=text,
                         font=("Consolas", 10),
                         bg=COLORS['card'], fg=score_color,
                         anchor='w').pack(fill='x', padx=20, pady=2)

        # 显示建议
        improvements = session.get('improvements', [])
        tk.Label(self.suggestions_frame, text="💡 改进建议",
                 font=("Microsoft YaHei", 13, "bold"),
                 bg=COLORS['card'], fg=COLORS['text']).pack(pady=(15, 5))

        for tip in improvements:
            tk.Label(self.suggestions_frame, text=f"• {tip}",
                     font=("Microsoft YaHei", 10),
                     bg=COLORS['card'], fg='#856404',
                     anchor='w').pack(fill='x', padx=20, pady=2)

    def _delete_history(self):
        """删除历史记录"""
        selection = self.history_listbox.curselection()
        if not selection:
            messagebox.showwarning("提示", "请先选择一条记录")
            return

        idx = selection[0]
        src, session = self.all_sessions[idx]

        if src == 'demo':
            messagebox.showinfo("提示", "演示数据无法删除")
            return

        if messagebox.askyesno("确认", "确定要删除这条记录吗？"):
            self.simulator.delete_session(session['session_id'])
            self._load_history()
            messagebox.showinfo("成功", "删除成功")

    def _load_demo_data(self):
        """加载演示数据"""
        messagebox.showinfo("演示数据", "演示数据已加载！\n\n请到「📚 历史记录」中查看。")
        self._show_history()


# ============================================================
# 启动程序
# ============================================================
def main():
    root = tk.Tk()
    app = InterviewSimulatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
