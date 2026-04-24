"""
核心模拟器 - 面试流程控制与评分引擎
"""
import random
import datetime
import json
import os
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass, asdict

from config import (
    SCENARIOS, SCORE_DIMENSIONS, FEEDBACK_TEMPLATES,
    IMPROVEMENT_TIPS, DEMO_SESSIONS, get_scenario_by_id,
    get_questions_by_scenario, get_level, get_feedback,
    calculate_weighted_score, InterviewScenario, InterviewQuestion
)


# ============================================================
# 面试会话数据
# ============================================================
@dataclass
class InterviewSession:
    """面试会话"""
    session_id: str
    scenario_id: str
    start_time: str
    end_time: Optional[str]
    current_question: int
    answers: List[Dict]
    scores: Dict[str, float]
    overall_score: float
    status: str  # ongoing/completed/abandoned


# ============================================================
# 文本分析器（模拟AI评分）
# ============================================================
class TextAnalyzer:
    """文本分析器 - 模拟AI对回答进行评分"""

    # 正面关键词（加分项）
    POSITIVE_KEYWORDS = [
        # 表达能力
        "清晰", "有条理", "简洁", "重点", "结构", "层次", "总分", "第一第二第三",
        # 内容质量
        "数据", "具体", "案例", "项目", "成果", "业绩", "完成", "达成", "超额",
        "负责", "主导", "参与", "提升", "增长", "优化", "改进", "创新",
        # 自信程度
        "自信", "确定", "一定", "绝对", "完全", "非常有信心", "一定可以",
        # 问题解决
        "分析", "解决", "方案", "思路", "步骤", "原因", "措施", "对策",
        "首先其次最后", "分析问题", "排查", "定位", "优化",
        # 态度
        "感谢", "请教", "学习", "提升", "改进", "配合", "团队", "合作"
    ]

    # 负面关键词（减分项）
    NEGATIVE_KEYWORDS = [
        "大概", "可能", "应该", "也许", "不清楚", "不知道", "没想过", "没考虑",
        "差不多", "还行", "一般", "普通", "平庸", "马马虎虎",
        "紧张", "害怕", "担心", "犹豫", "纠结", "算了", "随便"
    ]

    @classmethod
    def analyze_answer(cls, answer: str, question: InterviewQuestion) -> Dict[str, float]:
        """
        分析回答，给出各维度评分
        返回：{'expression': 85, 'content': 78, ...}
        """
        if not answer or len(answer.strip()) < 10:
            return {
                'expression': 40,
                'content': 35,
                'confidence': 30,
                'problem_solving': 40,
                'attitude': 60
            }

        answer_lower = answer.lower()
        scores = {}

        # 1. 表达能力评分
        expression_score = cls._score_expression(answer)
        scores['expression'] = expression_score

        # 2. 内容质量评分
        content_score = cls._score_content(answer, question)
        scores['content'] = content_score

        # 3. 自信程度评分
        confidence_score = cls._score_confidence(answer)
        scores['confidence'] = confidence_score

        # 4. 问题解决评分
        problem_score = cls._score_problem_solving(answer, question)
        scores['problem_solving'] = problem_score

        # 5. 态度礼仪评分
        attitude_score = cls._score_attitude(answer)
        scores['attitude'] = attitude_score

        return scores

    @classmethod
    def _score_expression(cls, answer: str) -> float:
        """评分表达能力"""
        score = 60.0  # 基础分

        # 加分项
        good_structures = ["首先", "其次", "最后", "第一", "第二", "第三", "总-分-总", "总的来说"]
        for s in good_structures:
            if s in answer:
                score += 8

        # 长度适中加分（100-500字）
        length = len(answer)
        if 100 <= length <= 500:
            score += 10
        elif length > 500:
            score += 5  # 过长适当扣分
        elif length < 100:
            score -= 10

        # 关键词匹配加分
        positive_count = sum(1 for k in cls.POSITIVE_KEYWORDS[:10] if k in answer)
        score += min(positive_count * 3, 15)

        return min(max(score, 0), 100)

    @classmethod
    def _score_content(cls, answer: str, question: InterviewQuestion) -> float:
        """评分内容质量"""
        score = 55.0  # 基础分

        # 检查关键内容匹配
        key_hits = 0
        for keyword in question.key_words:
            if keyword in answer:
                key_hits += 1
        score += key_hits * 8

        # 数据量化加分
        has_numbers = any(c.isdigit() for c in answer)
        if has_numbers:
            score += 10

        # 项目/案例提及加分
        case_keywords = ["项目", "案例", "经历", "工作", "任务"]
        if any(k in answer for k in case_keywords):
            score += 8

        # 百分比和增长词
        if "%" in answer or "增长" in answer or "提升" in answer:
            score += 5

        return min(max(score, 0), 100)

    @classmethod
    def _score_confidence(cls, answer: str) -> float:
        """评分自信程度"""
        score = 60.0

        # 负面词减分
        for k in cls.NEGATIVE_KEYWORDS:
            if k in answer:
                score -= 8

        # 正面词加分
        confidence_words = ["一定", "绝对", "确定", "自信", "完全可以", "非常有信心"]
        for w in confidence_words:
            if w in answer:
                score += 6

        # 长度适中表示思路清晰
        if 50 <= len(answer) <= 400:
            score += 8

        return min(max(score, 0), 100)

    @classmethod
    def _score_problem_solving(cls, answer: str, question: InterviewQuestion) -> float:
        """评分问题解决能力"""
        score = 55.0

        # 解决方案类关键词
        solution_keywords = ["方案", "措施", "对策", "方法", "策略", "步骤", "计划"]
        if any(k in answer for k in solution_keywords):
            score += 12

        # 分析类关键词
        analysis_keywords = ["分析", "原因", "问题", "原因有", "分析后"]
        if any(k in answer for k in analysis_keywords):
            score += 10

        # STAR法则提及或应用
        if "situation" in answer.lower() or "task" in answer.lower() or "action" in answer.lower() or "result" in answer.lower():
            score += 15
        # 隐含STAR结构
        if any(k in answer for k in ["当时", "负责", "采取了", "最终"]):
            score += 10

        # 逻辑连接词
        logic_words = ["因为", "所以", "因此", "不过", "但是", "然后"]
        if any(w in answer for w in logic_words):
            score += 5

        return min(max(score, 0), 100)

    @classmethod
    def _score_attitude(cls, answer: str) -> float:
        """评分态度礼仪"""
        score = 70.0  # 基础分较高

        # 正面态度词
        positive_attitude = ["感谢", "请教", "学习", "提升", "改进", "配合", "团队", "合作", "谢谢"]
        for w in positive_attitude:
            if w in answer:
                score += 5

        # 负面态度词
        negative_attitude = ["抱怨", "推卸", "无所谓", "不关我事"]
        for w in negative_attitude:
            if w in answer:
                score -= 10

        return min(max(score, 0), 100)

    @classmethod
    def get_improvement_tips(cls, scores: Dict[str, float]) -> List[str]:
        """根据薄弱维度生成改进建议"""
        tips = []

        # 找出得分最低的维度
        sorted_dims = sorted(scores.items(), key=lambda x: x[1])

        for dim, score in sorted_dims[:3]:  # 取最差的3个维度
            if dim in IMPROVEMENT_TIPS:
                tip = random.choice(IMPROVEMENT_TIPS[dim])
                tips.append(tip)

        return tips


# ============================================================
# 面试模拟器
# ============================================================
class InterviewSimulator:
    """面试模拟器主类"""

    def __init__(self, storage_path: str = "./data"):
        self.storage_path = storage_path
        self.current_session: Optional[InterviewSession] = None
        self.analyzer = TextAnalyzer()
        os.makedirs(storage_path, exist_ok=True)

    def start_session(self, scenario_id: str) -> Tuple[InterviewSession, InterviewQuestion]:
        """开始新的面试会话"""
        # 生成会话ID
        session_id = f"session_{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}"

        # 获取场景和题目
        scenario = get_scenario_by_id(scenario_id)
        questions = get_questions_by_scenario(scenario_id)

        # 创建会话
        self.current_session = InterviewSession(
            session_id=session_id,
            scenario_id=scenario_id,
            start_time=datetime.datetime.now().isoformat(),
            end_time=None,
            current_question=0,
            answers=[],
            scores={},
            overall_score=0.0,
            status="ongoing"
        )

        # 保存会话
        self._save_session()

        return self.current_session, questions[0] if questions else None

    def submit_answer(self, answer: str, question_index: int) -> Dict:
        """提交回答，获取即时反馈"""
        if not self.current_session:
            return {"error": "No active session"}

        # 获取当前题目
        questions = get_questions_by_scenario(self.current_session.scenario_id)
        if question_index >= len(questions):
            return {"error": "Invalid question index"}

        question = questions[question_index]

        # 分析回答
        answer_scores = self.analyzer.analyze_answer(answer, question)

        # 记录答案
        answer_record = {
            "question_id": question.id,
            "question": question.question,
            "answer": answer,
            "scores": answer_scores,
            "timestamp": datetime.datetime.now().isoformat()
        }
        self.current_session.answers.append(answer_record)

        # 更新总分
        self._update_total_scores()

        # 生成反馈
        feedback = self._generate_answer_feedback(answer_scores, question)

        # 下一个问题
        next_question = questions[question_index + 1] if question_index + 1 < len(questions) else None

        # 判断是否完成
        is_complete = (question_index + 1) >= len(questions)

        # 保存会话
        self._save_session()

        return {
            "scores": answer_scores,
            "feedback": feedback,
            "next_question": asdict(next_question) if next_question else None,
            "is_complete": is_complete,
            "question_index": question_index + 1,
            "total_questions": len(questions)
        }

    def _update_total_scores(self):
        """更新累计分数"""
        if not self.current_session.answers:
            return

        total_scores = {
            'expression': [],
            'content': [],
            'confidence': [],
            'problem_solving': [],
            'attitude': []
        }

        for answer in self.current_session.answers:
            for dim, score in answer['scores'].items():
                if dim in total_scores:
                    total_scores[dim].append(score)

        # 计算平均分
        avg_scores = {}
        for dim, scores in total_scores.items():
            if scores:
                avg_scores[dim] = round(sum(scores) / len(scores), 1)
            else:
                avg_scores[dim] = 0.0

        self.current_session.scores = avg_scores
        self.current_session.overall_score = calculate_weighted_score(avg_scores)

    def _generate_answer_feedback(self, scores: Dict[str, float], question: InterviewQuestion) -> str:
        """生成单题反馈"""
        feedback_lines = []

        feedback_lines.append("📋 **回答分析**\n")

        # 各维度反馈
        for dim, score in scores.items():
            if dim in SCORE_DIMENSIONS:
                dim_info = SCORE_DIMENSIONS[dim]
                level = get_level(score)
                level_text = {"excellent": "🌟 优秀", "good": "👍 良好", "fair": "💡 需改进", "poor": "❌ 不足"}[level]

                feedback_lines.append(f"{dim_info.icon} **{dim_info.name}** [{level_text}]: {score}分")
                feedback_lines.append(f"   {get_feedback(dim, score)}")

        # 追问提示
        feedback_lines.append(f"\n💬 **追问参考**: {question.follow_up}")

        # 优秀回答示例
        feedback_lines.append(f"\n✨ **优秀回答示例**:")
        feedback_lines.append(f"「{question.good_answer[:150]}...」")

        return "\n".join(feedback_lines)

    def complete_session(self) -> Dict:
        """完成面试会话，生成最终报告"""
        if not self.current_session:
            return {"error": "No active session"}

        self.current_session.status = "completed"
        self.current_session.end_time = datetime.datetime.now().isoformat()

        # 获取改进建议
        improvement_tips = self.analyzer.get_improvement_tips(self.current_session.scores)

        # 生成综合报告
        report = {
            "session": asdict(self.current_session),
            "scenario": asdict(get_scenario_by_id(self.current_session.scenario_id)),
            "overall_feedback": self._generate_overall_feedback(),
            "improvement_tips": improvement_tips,
            "dimension_breakdown": self._get_dimension_breakdown()
        }

        # 保存最终报告
        self._save_report(report)

        return report

    def _generate_overall_feedback(self) -> str:
        """生成综合评价"""
        if not self.current_session:
            return ""

        score = self.current_session.overall_score
        scenario = get_scenario_by_id(self.current_session.scenario_id)

        if score >= 85:
            level = "🌟 优秀"
            desc = "你的表现非常出色！"
        elif score >= 70:
            level = "👍 良好"
            desc = "整体表现不错，有提升空间。"
        elif score >= 55:
            level = "💡 需改进"
            desc = "基本符合要求，需要针对性练习。"
        else:
            level = "❌ 不足"
            desc = "建议系统学习面试技巧，多做模拟练习。"

        feedback = f"""
## 📊 综合评价

**面试类型**: {scenario.icon} {scenario.name}
**总体得分**: {score}分 [{level}]

{desc}

**各维度表现**:
"""

        for dim, score in self.current_session.scores.items():
            if dim in SCORE_DIMENSIONS:
                bar = "█" * int(score / 10) + "░" * (10 - int(score / 10))
                feedback += f"- {SCORE_DIMENSIONS[dim].icon} {SCORE_DIMENSIONS[dim].name}: {bar} {score}分\n"

        return feedback.strip()

    def _get_dimension_breakdown(self) -> List[Dict]:
        """获取维度分析详情"""
        breakdown = []
        for dim, score in self.current_session.scores.items():
            if dim in SCORE_DIMENSIONS:
                dim_info = SCORE_DIMENSIONS[dim]
                breakdown.append({
                    "name": dim_info.name,
                    "icon": dim_info.icon,
                    "score": score,
                    "weight": dim_info.weight,
                    "weighted": round(score * dim_info.weight, 1),
                    "description": dim_info.description,
                    "level": get_level(score),
                    "feedback": get_feedback(dim, score),
                    "tips": random.sample(IMPROVEMENT_TIPS.get(dim, []), min(2, len(IMPROVEMENT_TIPS.get(dim, []))))
                })
        return breakdown

    def _save_session(self):
        """保存当前会话"""
        if not self.current_session:
            return

        filepath = os.path.join(self.storage_path, f"{self.current_session.session_id}.json")
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(asdict(self.current_session), f, ensure_ascii=False, indent=2)

    def _save_report(self, report: Dict):
        """保存最终报告"""
        if not self.current_session:
            return

        filepath = os.path.join(self.storage_path, f"{self.current_session.session_id}_report.json")
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)

    def load_sessions(self) -> List[Dict]:
        """加载历史会话"""
        sessions = []
        for f in os.listdir(self.storage_path):
            if f.endswith('.json') and not f.endswith('_report.json'):
                try:
                    with open(os.path.join(self.storage_path, f), 'r', encoding='utf-8') as file:
                        data = json.load(file)
                        if data.get('status') == 'completed':
                            sessions.append(data)
                except:
                    pass

        # 按时间排序
        sessions.sort(key=lambda x: x.get('start_time', ''), reverse=True)
        return sessions

    def delete_session(self, session_id: str):
        """删除会话"""
        filepath = os.path.join(self.storage_path, f"{session_id}.json")
        report_filepath = os.path.join(self.storage_path, f"{session_id}_report.json")

        if os.path.exists(filepath):
            os.remove(filepath)
        if os.path.exists(report_filepath):
            os.remove(report_filepath)

    def load_demo_data(self) -> List[Dict]:
        """加载演示数据"""
        return DEMO_SESSIONS
