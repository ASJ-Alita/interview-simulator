"""
配置模块 - 面试场景、题库、评分规则
"""
from dataclasses import dataclass
from typing import List, Dict, Tuple
import random
import datetime


# ============================================================
# 面试场景定义
# ============================================================
@dataclass
class InterviewScenario:
    """面试场景"""
    id: str
    name: str
    icon: str
    description: str
    target_role: str
    difficulty: str  # 初级/中级/高级
    question_count: int
    time_limit: int  # 分钟
    focus_areas: List[str]
    tips: List[str]


SCENARIOS = [
    InterviewScenario(
        id="new_hire",
        name="新员工自我介绍",
        icon="👋",
        description="模拟新员工入职自我介绍场景",
        target_role="企业新员工",
        difficulty="初级",
        question_count=3,
        time_limit=5,
        focus_areas=["表达能力", "自信程度", "个人亮点"],
        tips=["保持微笑", "语速适中", "突出个人优势"]
    ),
    InterviewScenario(
        id="team_leader",
        name="团队管理面试",
        icon="👔",
        description="模拟团队管理岗位晋升面试",
        target_role="团队管理者",
        difficulty="高级",
        question_count=4,
        time_limit=10,
        focus_areas=["管理经验", "问题解决", "团队建设", "目标达成"],
        tips=["用STAR法则回答", "量化成果", "展示领导力"]
    ),
    InterviewScenario(
        id="sales",
        name="销售岗位面试",
        icon="💼",
        description="模拟销售岗位竞聘面试",
        target_role="销售人员",
        difficulty="中级",
        question_count=3,
        time_limit=8,
        focus_areas=["沟通技巧", "抗压能力", "业绩证明"],
        tips=["突出销售业绩", "展示客户关系", "强调目标导向"]
    ),
    InterviewScenario(
        id="tech",
        name="技术岗位面试",
        icon="💻",
        description="模拟技术岗位专业面试",
        target_role="技术人员",
        difficulty="高级",
        question_count=4,
        time_limit=12,
        focus_areas=["专业知识", "项目经验", "问题分析", "学习能力"],
        tips=["技术细节要准确", "展示解决问题的思路", "体现持续学习"]
    ),
    InterviewScenario(
        id="customer_service",
        name="客户服务面试",
        icon="😊",
        description="模拟客户服务岗位面试",
        target_role="客服人员",
        difficulty="初级",
        question_count=3,
        time_limit=6,
        focus_areas=["沟通能力", "情绪管理", "服务意识"],
        tips=["展现耐心", "强调服务意识", "举实例说明"]
    ),
    InterviewScenario(
        id="presentation",
        name="竞聘演讲",
        icon="🎤",
        description="模拟岗位竞聘演讲场景",
        target_role="竞聘者",
        difficulty="中级",
        question_count=2,
        time_limit=8,
        focus_areas=["演讲技巧", "逻辑表达", "个人优势"],
        tips=["结构清晰", "控制时间", "自信表达"]
    ),
]


# ============================================================
# 面试题库
# ============================================================
@dataclass
class InterviewQuestion:
    """面试问题"""
    id: str
    scenario_id: str
    question: str
    follow_up: str
    evaluation_points: List[str]
    good_answer: str
    key_words: List[str]


QUESTIONS = {
    "new_hire": [
        InterviewQuestion(
            id="new_1",
            scenario_id="new_hire",
            question="请做一个简短的自我介绍，让大家认识你。",
            follow_up="你觉得自己最大的优势是什么？",
            evaluation_points=["表达清晰度", "内容结构", "个人亮点"],
            good_answer="面试官好，我是XXX，毕业于XX大学XX专业。之前在XX公司担任XX岗位，有X年相关经验。我擅长XX，曾经主导过XX项目。今天很高兴加入这个团队，希望能发挥我的专业优势，为团队贡献力量。",
            key_words=["教育背景", "工作经验", "专业技能", "个人优势", "团队贡献"]
        ),
        InterviewQuestion(
            id="new_2",
            scenario_id="new_hire",
            question="你为什么选择加入我们公司？",
            follow_up="你对公司了解多少？",
            evaluation_points=["职业规划", "公司了解", "真诚度"],
            good_answer="我看好公司的发展前景和行业地位，特别是公司在XX方面的创新理念与我的职业规划高度契合。我相信在这里能发挥我的专长，同时获得更多成长机会。",
            key_words=["发展前景", "行业地位", "创新理念", "职业规划", "成长机会"]
        ),
        InterviewQuestion(
            id="new_3",
            scenario_id="new_hire",
            question="入职后你有什么计划和目标？",
            follow_up="你打算如何实现这些目标？",
            evaluation_points=["规划能力", "目标明确", "可执行性"],
            good_answer="短期内，我会尽快熟悉业务流程和团队成员，融入团队。中期目标是独立承担重要项目，为团队创造价值。长期来看，我希望成为公司XX领域的专家，与公司共同成长。",
            key_words=["短期计划", "中期目标", "长期愿景", "业务熟悉", "价值创造"]
        ),
    ],
    "team_leader": [
        InterviewQuestion(
            id="lead_1",
            scenario_id="team_leader",
            question="请分享一次你成功带领团队完成项目的经历。",
            follow_up="你在团队中扮演了什么角色？遇到了什么困难？",
            evaluation_points=["领导力", "项目管理", "问题解决", "团队协作"],
            good_answer="在XX项目中，我作为项目负责人，带领X人团队在3个月内完成了XX目标。面对资源紧张的困难，我通过优化分工、协调资源、有效沟通，最终提前1周交付，项目得到客户高度认可。",
            key_words=["STAR法则", "项目成果", "团队规模", "问题解决", "量化成果"]
        ),
        InterviewQuestion(
            id="lead_2",
            scenario_id="team_leader",
            question="团队成员出现矛盾或冲突时，你会怎么处理？",
            follow_up="有没有具体的案例？",
            evaluation_points=["冲突管理", "沟通能力", "公正性"],
            good_answer="首先，我会分别与当事人单独沟通，了解各自立场和诉求。然后，我会组织面对面的沟通会议，引导双方换位思考。最后，根据情况制定解决方案，并持续跟进后续表现。",
            key_words=["单独沟通", "换位思考", "公正调解", "解决方案", "持续跟进"]
        ),
        InterviewQuestion(
            id="lead_3",
            scenario_id="team_leader",
            question="如何激励团队成员，提升团队整体绩效？",
            follow_up="你通常用什么方式表扬和批评下属？",
            evaluation_points=["激励机制", "绩效管理", "正向引导"],
            good_answer="我会根据成员的不同需求采用差异化激励：物质激励包括绩效奖金、晋升机会；精神激励包括公开表扬、授权挑战性任务。同时，我会定期一对一沟通，了解他们的职业发展诉求。",
            key_words=["差异化激励", "物质奖励", "精神激励", "职业发展", "一对一沟通"]
        ),
        InterviewQuestion(
            id="lead_4",
            scenario_id="team_leader",
            question="作为管理者，你如何平衡业务目标和团队成长？",
            follow_up="当两者冲突时，你会如何取舍？",
            evaluation_points=["战略思维", "长期视角", "决策能力"],
            good_answer="短期看业务结果，长期看团队能力。我会在确保业务目标达成的同时，重视团队培训和轮岗机会。当两者冲突时，我会优先保重点业务，但会承诺后续补上团队建设活动。",
            key_words=["短期目标", "长期能力", "平衡艺术", "战略思维", "承诺兑现"]
        ),
    ],
    "sales": [
        InterviewQuestion(
            id="sale_1",
            scenario_id="sales",
            question="请分享一下你最好的销售业绩，用数据说明。",
            follow_up="你是如何达成这个业绩的？",
            evaluation_points=["业绩量化", "销售能力", "成功方法"],
            good_answer="在XX年，我完成了XX万的销售额，超额完成目标30%。我的成功关键：1）深耕XX客户群体，建立稳定关系；2）精准把握客户需求，提供定制方案；3）高效的跟进和谈判技巧。",
            key_words=["销售业绩", "超额完成", "客户关系", "定制方案", "高效跟进"]
        ),
        InterviewQuestion(
            id="sale_2",
            scenario_id="sales",
            question="面对一个犹豫不决的客户，你会怎么做？",
            follow_up="有没有失败的销售经历？",
            evaluation_points=["销售技巧", "客户心理", "问题处理"],
            good_answer="我会先倾听客户的顾虑，了解真正的担忧点。然后针对性地解决：1）提供更多成功案例；2）强调产品价值和投资回报；3）适当施压，设置决策期限。如果仍不成交，也会保持联系，等待时机。",
            key_words=["倾听客户", "针对性解决", "成功案例", "价值传递", "持续跟进"]
        ),
        InterviewQuestion(
            id="sale_3",
            scenario_id="sales",
            question="如何开发和维护大客户关系？",
            follow_up="你有什么客户关系管理的经验？",
            evaluation_points=["大客户管理", "关系维护", "商业敏感"],
            good_answer="大客户维护关键：1）专人专岗，定期拜访；2）深度了解业务，提供超出预期的服务；3）挖掘二次销售机会；4）建立高层对话机制。我会使用CRM系统记录客户信息，确保服务连贯性。",
            key_words=["大客户", "定期拜访", "深度服务", "二次销售", "CRM管理"]
        ),
    ],
    "tech": [
        InterviewQuestion(
            id="tech_1",
            scenario_id="tech",
            question="请介绍你最擅长的技术领域，以及最近学习的新技术。",
            follow_up="你如何保持技术学习？",
            evaluation_points=["技术深度", "学习能力", "技术热情"],
            good_answer="我最擅长XX领域，曾主导设计了XX系统。最近在学习XX技术，通过官方文档、实战项目、加入技术社区等方式提升。我认为技术人需要保持好奇心和持续学习的态度。",
            key_words=["技术专长", "项目经验", "新技术学习", "学习方式", "技术热情"]
        ),
        InterviewQuestion(
            id="tech_2",
            scenario_id="tech",
            question="遇到一个复杂的技术问题，你会如何解决？",
            follow_up="有没有印象深刻的技术挑战？",
            evaluation_points=["问题分析", "解决思路", "技术排查"],
            good_answer="我的解决思路：1）复现问题，明确边界；2）拆解问题，逐层排查；3）查阅文档和技术博客；4）向社区或同事求助；5）总结复盘，形成知识沉淀。之前遇到的XX问题就是这样解决的。",
            key_words=["问题复现", "拆解分析", "文档查阅", "团队协作", "复盘总结"]
        ),
        InterviewQuestion(
            id="tech_3",
            scenario_id="tech",
            question="在团队项目中，如何确保代码质量和开发效率？",
            follow_up="你如何进行代码评审？",
            evaluation_points=["代码质量", "团队协作", "工程化"],
            good_answer="我通过以下方式保证：1）制定代码规范，使用lint工具；2）Git分支管理，代码评审；3）自动化测试覆盖核心逻辑；4）定期技术分享和代码走查；5）文档沉淀。我每周会组织一次代码评审会。",
            key_words=["代码规范", "代码评审", "自动化测试", "Git流程", "文档沉淀"]
        ),
        InterviewQuestion(
            id="tech_4",
            scenario_id="tech",
            question="如果让你设计一个新系统，你会考虑哪些方面？",
            follow_up="举一个你设计过的系统例子？",
            evaluation_points = ["系统设计", "架构思维", "全局观"],
            good_answer="系统设计要考虑：1）需求分析，明确核心功能；2）技术选型，权衡利弊；3）架构设计，高可用、可扩展；4）安全性和性能；5）运维监控。之前设计的XX系统，日均处理XX请求，稳定性达到99.9%。",
            key_words=["需求分析", "技术选型", "架构设计", "高可用", "可扩展"]
        ),
    ],
    "customer_service": [
        InterviewQuestion(
            id="cs_1",
            scenario_id="customer_service",
            question="遇到情绪激动的客户，你会怎么处理？",
            follow_up="有没有被投诉的经历？",
            evaluation_points=["情绪管理", "沟通技巧", "服务意识"],
            good_answer="首先，我会保持冷静，用专业态度应对。然后：1）认真倾听，让客户发泄情绪；2）表示理解和歉意；3）快速定位问题；4）提供解决方案并承诺跟进；5）事后复盘，改进流程。",
            key_words=["保持冷静", "倾听发泄", "理解道歉", "快速解决", "事后复盘"]
        ),
        InterviewQuestion(
            id="cs_2",
            scenario_id="customer_service",
            question="如何平衡客户满意度和公司利益？",
            follow_up="有没有难以满足的客户要求？",
            evaluation_points=["服务意识", "商业思维", "问题解决"],
            good_answer="我认为客户满意和公司利益不是对立的。优质的服务能带来客户忠诚和口碑推荐，最终提升公司收益。面对不合理要求，我会：1）解释公司政策；2）提供替代方案；3）争取内部资源支持；4）升级处理。",
            key_words=["服务价值", "客户忠诚", "口碑效应", "替代方案", "内部协调"]
        ),
        InterviewQuestion(
            id="cs_3",
            scenario_id="customer_service",
            question="如何提升客户满意度和复购率？",
            follow_up="你有什么客户回访的经验？",
            evaluation_points=["服务优化", "客户维护", "数据分析"],
            good_answer="我会从几方面入手：1）主动回访，了解使用体验；2）个性化服务，推荐适合产品；3）VIP客户特殊权益；4）定期关怀和节日问候；5）收集反馈，持续优化服务流程。",
            key_words=["主动回访", "个性化服务", "VIP权益", "客户关怀", "反馈优化"]
        ),
    ],
    "presentation": [
        InterviewQuestion(
            id="pre_1",
            scenario_id="presentation",
            question="请做一个3分钟的竞聘演讲，阐述你的优势和胜任理由。",
            follow_up="你认为自己最需要提升的是什么？",
            evaluation_points=["演讲结构", "自信表达", "个人亮点", "逻辑清晰"],
            good_answer="尊敬的评委，大家好！我是XX，这次竞聘XX岗位。【过去】我有X年XX经验，曾主导XX项目，业绩XX。【优势】我具备三大核心竞争力：1）专业能力...【规划】如果竞聘成功，我计划...【结尾】请各位评委给我一个机会，我一定不负期望！",
            key_words=["自我介绍", "过去成绩", "核心优势", "未来规划", "自信结尾"]
        ),
        InterviewQuestion(
            id="pre_2",
            scenario_id="presentation",
            question="假设你竞聘成功，你将如何开展新岗位工作？",
            follow_up="你预计多久能看到成效？",
            evaluation_points=["工作规划", "目标设定", "落地能力"],
            good_answer="分三阶段：1）融入期（1-2月）：熟悉团队、业务、流程；2）发展期（3-6月）：优化现有工作，试点创新；3）突破期（6-12月）：达成XX目标，形成可复制的经验。预计3个月见到初步成效。",
            key_words=["分阶段规划", "短期融入", "中期发展", "长期突破", "目标承诺"]
        ),
    ],
}


# ============================================================
# 评分维度定义
# ============================================================
@dataclass
class ScoreDimension:
    """评分维度"""
    name: str
    icon: str
    weight: float
    description: str
    max_score: int
    keywords: List[str]


SCORE_DIMENSIONS = {
    "expression": ScoreDimension(
        name="表达能力",
        icon="🗣️",
        weight=0.25,
        description="语言的清晰度、流畅度、组织性",
        max_score=100,
        keywords=["清晰", "流畅", "有条理", "简洁", "重点突出"]
    ),
    "content": ScoreDimension(
        name="内容质量",
        icon="📝",
        weight=0.30,
        description="回答的完整性、逻辑性、专业性",
        max_score=100,
        keywords=["完整", "逻辑", "专业", "深度", "实例"]
    ),
    "confidence": ScoreDimension(
        name="自信程度",
        icon="💪",
        weight=0.15,
        description="表达的自信程度、眼神交流、肢体语言",
        max_score=100,
        keywords=["自信", "坚定", "从容", "自然", "积极"]
    ),
    "problem_solving": ScoreDimension(
        name="问题解决",
        icon="🎯",
        weight=0.20,
        description="面对追问的应变能力、思考深度",
        max_score=100,
        keywords=["分析", "解决", "应变", "思路", "全面"]
    ),
    "attitude": ScoreDimension(
        name="态度礼仪",
        icon="🙋",
        weight=0.10,
        description="态度是否诚恳、礼貌、尊重",
        max_score=100,
        keywords=["诚恳", "礼貌", "尊重", "谦虚", "积极"]
    ),
}


# ============================================================
# 反馈模板
# ============================================================
FEEDBACK_TEMPLATES = {
    "expression": {
        "excellent": "🎯 表达非常出色！逻辑清晰、层次分明，让面试官能快速抓住重点。",
        "good": "✅ 表达基本清晰，可以适当优化结构，让回答更有条理。",
        "fair": "⚠️ 表达略显混乱，建议使用「总-分-总」或STAR法则组织答案。",
        "poor": "❌ 表达不够清晰，建议多练习口头表达，用框架来组织思路。"
    },
    "content": {
        "excellent": "🌟 内容非常充实！既有理论高度，又有实践案例，数据支撑有力。",
        "good": "👍 内容比较完整，可以增加更多具体案例和数据支撑。",
        "fair": "💡 内容偏笼统，建议多使用具体数字和真实案例来支撑观点。",
        "poor": "📋 内容深度不足，建议先系统学习相关知识，再结合实际经验回答。"
    },
    "confidence": {
        "excellent": "💯 自信满满！眼神坚定、语气从容，给面试官留下深刻印象。",
        "good": "😊 表现比较自信，可以更加从容淡定，不要过于紧张。",
        "fair": "😅 稍显紧张，建议多做模拟练习，增强实战经验。",
        "poor": "😰 明显缺乏自信，建议对着镜子多练习，建立信心。"
    },
    "problem_solving": {
        "excellent": "🧠 问题解决能力出众！面对追问能从多角度分析，给出解决方案。",
        "good": "🎯 有一定的应变能力，可以进一步培养系统性问题分析思维。",
        "fair": "🤔 分析问题比较表面，建议学习结构化问题分析方法（如MECE）。",
        "poor": "😵 面对追问有些手足无措，建议多进行模拟面试练习。"
    },
    "attitude": {
        "excellent": "🙌 态度非常端正！谦虚有礼、积极正面，给人好印象。",
        "good": "👌 态度良好，保持真诚和尊重即可。",
        "fair": "🤷 态度还行，但可以更加积极主动，展现求职热情。",
        "poor": "😒 需要注意态度礼仪，保持微笑和眼神交流。"
    },
}


# ============================================================
# 建议模板
# ============================================================
IMPROVEMENT_TIPS = {
    "expression": [
        "🗣️ 使用STAR法则组织行为面试题的回答",
        "📊 回答前先思考30秒，列出2-3个要点再开口",
        "✂️ 控制回答时长，单个问题控制在2-3分钟内",
        "🔄 练习「电梯演讲」，锻炼简洁表达能力"
    ],
    "content": [
        "📈 量化你的工作成果，用具体数字说服面试官",
        "📚 深入了解应聘岗位的行业知识和专业术语",
        "🎯 针对每个问题准备2-3个具体案例",
        "📝 回顾过去的工作经历，挖掘成功故事"
    ],
    "confidence": [
        "🪞 对着镜子练习，观察自己的表情和肢体语言",
        "👥 多进行模拟面试，熟能生巧",
        "💪 提前准备可能被问到的问题，有备而来",
        "🎭 保持微笑，即使紧张也要装出自信的样子"
    ],
    "problem_solving": [
        "🧩 学习结构化思维工具（SWOT、波特五力、MECE等）",
        "📊 遇到问题时，先分析再行动，不要急于下结论",
        "🔍 练习「5个为什么」分析法，深入挖掘问题根因",
        "📝 养成复盘习惯，总结解决问题的套路"
    ],
    "attitude": [
        "😊 保持微笑，展现积极正面的精神面貌",
        "👀 眼神交流，不要躲闪或低头",
        "🙏 用语礼貌，多用「请」「谢谢」「请教」等词汇",
        "🎯 表现出对岗位和公司的真诚兴趣"
    ],
}


# ============================================================
# 演示数据
# ============================================================
DEMO_SESSIONS = [
    {
        "id": "demo_001",
        "scenario": "team_leader",
        "date": "2026-04-20",
        "scores": {
            "expression": 78,
            "content": 82,
            "confidence": 75,
            "problem_solving": 80,
            "attitude": 85
        },
        "overall_score": 79.5,
        "feedback": "整体表现良好，回答有一定深度。但在表达结构上还有提升空间，建议使用STAR法则组织答案。",
        "improvements": [
            "🗣️ 建议使用STAR法则组织行为面试题回答",
            "📈 增加更多量化数据支撑你的观点",
            "🎯 面对追问时，可以先思考几秒再回答"
        ]
    },
    {
        "id": "demo_002",
        "scenario": "sales",
        "date": "2026-04-21",
        "scores": {
            "expression": 88,
            "content": 85,
            "confidence": 90,
            "problem_solving": 82,
            "attitude": 88
        },
        "overall_score": 86.6,
        "feedback": "表现非常出色！自信大方，表达清晰，展现了优秀的销售潜质。",
        "improvements": [
            "💡 可以学习更多专业知识，提升专业度",
            "🎯 面对压力面试时，保持冷静再思考",
            "📊 进一步挖掘数据化的成功案例"
        ]
    },
    {
        "id": "demo_003",
        "scenario": "tech",
        "date": "2026-04-22",
        "scores": {
            "expression": 72,
            "content": 78,
            "confidence": 70,
            "problem_solving": 75,
            "attitude": 80
        },
        "overall_score": 74.8,
        "feedback": "技术功底扎实，但表达需要加强。建议多练习口头表达，用通俗语言解释专业问题。",
        "improvements": [
            "🗣️ 用通俗语言解释技术概念，非技术人员也能听懂",
            "📊 多用项目案例说明你的技术能力",
            "💪 增强自信，技术人也可以很会表达"
        ]
    },
]


# ============================================================
# 工具函数
# ============================================================
def get_scenario_by_id(scenario_id: str) -> InterviewScenario:
    """根据ID获取面试场景"""
    for s in SCENARIOS:
        if s.id == scenario_id:
            return s
    return SCENARIOS[0]


def get_questions_by_scenario(scenario_id: str) -> List[InterviewQuestion]:
    """获取场景对应的面试题"""
    return QUESTIONS.get(scenario_id, [])


def get_level(score: float) -> str:
    """根据分数获取等级"""
    if score >= 85:
        return "excellent"
    elif score >= 70:
        return "good"
    elif score >= 55:
        return "fair"
    else:
        return "poor"


def get_feedback(dimension: str, score: float) -> str:
    """获取维度反馈"""
    level = get_level(score)
    return FEEDBACK_TEMPLATES.get(dimension, {}).get(level, "")


def calculate_weighted_score(scores: Dict[str, float]) -> float:
    """计算加权总分"""
    total = 0
    for dim, score in scores.items():
        if dim in SCORE_DIMENSIONS:
            total += score * SCORE_DIMENSIONS[dim].weight
    return round(total, 1)
