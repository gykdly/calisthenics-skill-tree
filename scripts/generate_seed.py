#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

skills = []

def add(id, zh, en, domain, role, tier, attrs, equipment=None, flags=None, sources=None):
    skills.append({
        "id": id,
        "name_zh": zh,
        "name_en": en,
        "domain": domain,
        "role": role,
        "tier": tier,
        "attributes": attrs,
        "equipment": equipment or [],
        "sensitivity_flags": flags or [],
        "source_tags": sources or ["og2", "complete_calisthenics_2"]
    })

# Foundations / control
add("wall_pushup","墙壁俯卧撑","Wall Push-Up","push","foundation",0,["horizontal_push"])
add("incline_pushup","上斜俯卧撑","Incline Push-Up","push","foundation",1,["horizontal_push"])
add("knee_pushup","跪姿俯卧撑","Knee Push-Up","push","side",1,["horizontal_push"])
add("pushup","标准俯卧撑","Push-Up","push","foundation",2,["horizontal_push","scapular_control"])
add("body_row","澳式划船","Body Row","pull","foundation",1,["horizontal_pull","scapular_control"],["bar"])
add("dead_hang","悬垂","Dead Hang","pull","foundation",1,["grip","shoulder_tolerance"],["bar"])
add("active_hang","主动悬垂","Active Hang","pull","foundation",2,["scapular_control","vertical_pull"],["bar"])
add("scap_pullup","肩胛引体","Scapular Pull-Up","pull","support",2,["scapular_control","vertical_pull"],["bar"])
add("scap_pushup","肩胛俯卧撑","Scapular Push-Up","push","support",1,["scapular_control","horizontal_push"])
add("support_hold","直臂支撑","Support Hold","support","foundation",1,["straight_arm_support","shoulder_stability"],["parallettes_optional"])
add("hollow_hold","Hollow Hold","Hollow Hold","core","foundation",1,["core_anti_extension"])
add("plank","平板支撑","Plank","core","foundation",1,["core_anti_extension"])
add("side_plank","侧桥","Side Plank","core","foundation",1,["core_lateral"])
add("dead_bug","Dead Bug","Dead Bug","core","foundation",1,["core_control"])
add("bird_dog","Bird Dog","Bird Dog","core","support",1,["core_control","cross_body_control"])
add("squat","标准深蹲","Bodyweight Squat","legs","foundation",1,["bilateral_leg_strength","ankle_mobility"])
add("deep_squat_hold","深蹲静止","Deep Squat Hold","mobility","support",1,["ankle_mobility","hip_mobility"])
add("glute_bridge","臀桥","Glute Bridge","legs","foundation",1,["posterior_chain","hip_extension"])
add("reverse_lunge","反向弓步","Reverse Lunge","legs","foundation",1,["single_leg_strength","balance"])
add("pike_hold","Pike 支撑","Pike Hold","handstand","foundation",1,["vertical_push","inversion_preparation"])
add("wrist_rock","手腕前倾适应","Wrist Rock / Lean","mobility","support",1,["wrist_capacity"])
add("crow_pose","乌鸦式","Crow Pose","handstand","side",2,["balance","wrist_capacity","straight_arm_support"])

# Push / one-arm push-up / dips
add("close_pushup","窄距俯卧撑","Close Push-Up","push","side",3,["horizontal_push","triceps"],sources=["cc","og2"])
add("diamond_pushup","钻石俯卧撑","Diamond Push-Up","push","side",3,["horizontal_push","triceps"])
add("decline_pushup","下斜俯卧撑","Decline Push-Up","push","side",3,["horizontal_push","vertical_push_transfer"])
add("uneven_pushup","偏重俯卧撑","Uneven Push-Up","push","main",4,["unilateral_push","horizontal_push"],sources=["cc"])
add("archer_pushup","弓箭手俯卧撑","Archer Push-Up","push","side",5,["unilateral_push","horizontal_push"])
add("assisted_one_arm_pushup","辅助单臂俯卧撑","Assisted One-Arm Push-Up","push","main",6,["unilateral_push"])
add("one_arm_pushup","单臂俯卧撑","One-Arm Push-Up","push","milestone",7,["unilateral_push"],sources=["cc","og2","complete_calisthenics_2"])
add("dip","双杠臂屈伸","Dip","push","main",4,["vertical_push","shoulder_stability"],["parallel_bars"])
add("straight_bar_dip","单杠臂屈伸","Straight-Bar Dip","push","main",5,["vertical_push","bar_support"],["bar"])
add("ring_dip","吊环臂屈伸","Ring Dip","push","side",6,["vertical_push","ring_stability"],["rings"])
add("pseudo_planche_pushup","伪俄挺俯卧撑","Pseudo Planche Push-Up","planche","main",5,["straight_arm_push_transfer","horizontal_push","wrist_capacity"])
add("planche_lean","俄挺前倾","Planche Lean","planche","support",4,["straight_arm_push","scapular_protraction","wrist_capacity"],flags=["wrist_high_demand"])
add("frog_stand","蛙式支撑","Frog Stand","planche","side",3,["balance","straight_arm_support"])
add("tuck_planche","团身俄挺","Tuck Planche","planche","main",6,["straight_arm_push","scapular_protraction"],flags=["wrist_high_demand"],sources=["btgb","og2","complete_calisthenics_2"])
add("adv_tuck_planche","进阶团身俄挺","Advanced Tuck Planche","planche","main",7,["straight_arm_push","core_anti_extension"],flags=["wrist_high_demand"],sources=["btgb","og2"])
add("straddle_planche","分腿俄挺","Straddle Planche","planche","main",8,["straight_arm_push","core_anti_extension"],flags=["wrist_high_demand"],sources=["btgb","og2"])
add("full_planche","全俄挺","Full Planche","planche","milestone",9,["straight_arm_push","core_anti_extension"],flags=["wrist_high_demand"],sources=["btgb","og2","complete_calisthenics_2"])

# Pull / explosive / one-arm pull-up / muscle-up
add("jackknife_pullup","折刀引体","Jackknife Pull-Up","pull","main",2,["vertical_pull"],["bar"],sources=["cc"])
add("half_pullup","半程引体","Half Pull-Up","pull","side",3,["vertical_pull"],["bar"],sources=["cc"])
add("pullup","标准引体向上","Pull-Up","pull","main",4,["vertical_pull","scapular_control","grip"],["bar"])
add("chinup","反手引体向上","Chin-Up","pull","side",4,["vertical_pull","biceps"],["bar"])
add("close_pullup","窄距引体","Close Pull-Up","pull","side",5,["vertical_pull"],["bar"],sources=["cc"])
add("chest_to_bar","胸碰杠引体","Chest-to-Bar Pull-Up","pull","main",5,["vertical_pull","upper_back"],["bar"])
add("high_pullup","高拉引体","High Pull-Up","pull","main",6,["explosive_pull","vertical_pull"],["bar"])
add("explosive_pullup","爆发引体","Explosive Pull-Up","pull","side",6,["explosive_pull"],["bar"])
add("archer_pullup","弓箭手引体","Archer Pull-Up","pull","main",6,["unilateral_pull","vertical_pull"],["bar"])
add("towel_assisted_oap","毛巾辅助单臂引体","Towel-Assisted One-Arm Pull-Up","pull","main",7,["unilateral_pull"],["bar","towel"])
add("assisted_oap","辅助单臂引体","Assisted One-Arm Pull-Up","pull","main",8,["unilateral_pull"],["bar"])
add("one_arm_pullup","单臂引体向上","One-Arm Pull-Up","pull","milestone",9,["unilateral_pull","grip"],["bar"],sources=["cc","og2"])
add("kipping_muscle_up","借力双力臂","Kipping Muscle-Up","hybrid","side",6,["explosive_pull","transition","bar_support"],["bar"])
add("bar_muscle_up","双力臂","Bar Muscle-Up","hybrid","milestone",7,["explosive_pull","transition","vertical_push"],["bar"])
add("strict_bar_muscle_up","严格双力臂","Strict Bar Muscle-Up","hybrid","milestone",8,["explosive_pull","transition","vertical_push"],["bar"],sources=["og2","complete_calisthenics_2"])

# Front lever / back lever
add("tuck_front_lever","团身前水平","Tuck Front Lever","front_lever","main",5,["straight_arm_pull","scapular_depression","core_anti_extension"],["bar"],sources=["btgb","og2","complete_calisthenics_2"])
add("adv_tuck_front_lever","进阶团身前水平","Advanced Tuck Front Lever","front_lever","main",6,["straight_arm_pull","core_anti_extension"],["bar"],sources=["btgb","og2"])
add("one_leg_front_lever","单腿前水平","One-Leg Front Lever","front_lever","main",7,["straight_arm_pull","core_anti_extension"],["bar"])
add("straddle_front_lever","分腿前水平","Straddle Front Lever","front_lever","main",7,["straight_arm_pull","core_anti_extension"],["bar"],sources=["btgb","og2"])
add("full_front_lever","全前水平","Full Front Lever","front_lever","milestone",8,["straight_arm_pull","core_anti_extension"],["bar"],sources=["btgb","og2","complete_calisthenics_2"])
add("skin_the_cat","Skin the Cat","Skin the Cat","back_lever","main",3,["shoulder_extension_control","straight_arm_pull"],["rings_or_bar"])
add("german_hang","德式悬垂","German Hang","back_lever","support",3,["shoulder_extension_tolerance"],["rings_or_bar"],flags=["shoulder_high_demand"])
add("tuck_back_lever","团身后水平","Tuck Back Lever","back_lever","main",4,["straight_arm_pull","shoulder_extension_control"],["rings_or_bar"],sources=["btgb","og2"])
add("adv_tuck_back_lever","进阶团身后水平","Advanced Tuck Back Lever","back_lever","main",5,["straight_arm_pull","shoulder_extension_control"],["rings_or_bar"])
add("straddle_back_lever","分腿后水平","Straddle Back Lever","back_lever","main",6,["straight_arm_pull","shoulder_extension_control"],["rings_or_bar"])
add("full_back_lever","全后水平","Full Back Lever","back_lever","milestone",7,["straight_arm_pull","shoulder_extension_control"],["rings_or_bar"],sources=["btgb","og2","complete_calisthenics_2"])

# Handstand / vertical push
add("wall_handstand","靠墙倒立","Wall Handstand","handstand","main",3,["balance_inversion","shoulder_stability","wrist_capacity"],["wall"])
add("chest_to_wall_handstand","面墙倒立","Chest-to-Wall Handstand","handstand","main",4,["balance_inversion","line_control","shoulder_stability"],["wall"])
add("heel_pull","脚跟离墙控制","Heel Pull","handstand","support",4,["balance_inversion","line_control"],["wall"])
add("freestanding_handstand_10s","自由倒立 10秒","Freestanding Handstand 10s","handstand","main",5,["balance_inversion","line_control"])
add("freestanding_handstand_30s","自由倒立 30秒","Freestanding Handstand 30s","handstand","milestone",6,["balance_inversion","line_control"])
add("pike_pushup","Pike 俯卧撑","Pike Push-Up","handstand_push","main",3,["vertical_push"])
add("elevated_pike_pushup","高位 Pike 俯卧撑","Elevated Pike Push-Up","handstand_push","main",4,["vertical_push"])
add("wall_hspu_partial","靠墙半程倒立撑","Partial Wall HSPU","handstand_push","main",5,["vertical_push","inversion_strength"],["wall"])
add("wall_hspu","靠墙倒立撑","Wall Handstand Push-Up","handstand_push","main",6,["vertical_push","inversion_strength"],["wall"])
add("freestanding_hspu","自由倒立撑","Freestanding Handstand Push-Up","handstand_push","milestone",8,["vertical_push","balance_inversion","inversion_strength"])
add("press_to_handstand","压起倒立","Press to Handstand","hybrid","milestone",8,["compression","straight_arm_support","balance_inversion","hip_mobility"])

# Core / compression / L-sit family
add("seated_compression_lift","坐姿压缩抬腿","Seated Compression Lift","core","support",2,["compression","hip_flexor_strength"])
add("tuck_support","团身支撑","Tuck Support","core","main",2,["straight_arm_support","compression"])
add("tuck_lsit","团身 L-Sit","Tuck L-Sit","core","main",3,["compression","straight_arm_support"])
add("one_leg_lsit","单腿 L-Sit","One-Leg L-Sit","core","side",4,["compression","straight_arm_support"])
add("lsit","L-Sit","L-Sit","core","milestone",5,["compression","straight_arm_support"],sources=["btgb","og2","complete_calisthenics_2"])
add("straddle_lsit","分腿 L-Sit","Straddle L-Sit","core","main",6,["compression","straight_arm_support","hip_mobility"])
add("vsit","V-Sit","V-Sit","core","milestone",7,["compression","straight_arm_support"],sources=["btgb","og2"])
add("manna","Manna","Manna","core","milestone",9,["compression","shoulder_extension_strength","straight_arm_support"],sources=["btgb","og2"])
add("hanging_knee_raise","悬垂屈膝举腿","Hanging Knee Raise","core","side",3,["compression","grip"],["bar"],flags=["lumbar_symptom_sensitive"])
add("hanging_leg_raise","悬垂直腿举腿","Hanging Leg Raise","core","side",5,["compression","grip"],["bar"],flags=["lumbar_symptom_sensitive"],sources=["cc","og2","complete_calisthenics_2"])
add("toes_to_bar","脚碰杠","Toes-to-Bar","core","side",6,["compression","grip"],["bar"],flags=["lumbar_symptom_sensitive"])
add("kneeling_ab_wheel","跪姿健腹轮","Kneeling Ab Wheel","core","side",4,["core_anti_extension"],["ab_wheel"],flags=["lumbar_symptom_sensitive"])
add("full_ab_wheel","站姿健腹轮","Full Ab Wheel","core","milestone",7,["core_anti_extension"],["ab_wheel"],flags=["lumbar_symptom_sensitive"])
add("dragon_flag","龙旗","Dragon Flag","core","milestone",7,["core_anti_extension","posterior_chain_control"],flags=["lumbar_symptom_sensitive"],sources=["og2"])

# Legs / posterior chain
add("split_squat","分腿蹲","Split Squat","legs","main",2,["single_leg_strength","balance"])
add("step_up","台阶上步","Step-Up","legs","side",2,["single_leg_strength","balance"],["box"])
add("cossack_squat","哥萨克深蹲","Cossack Squat","legs","side",3,["single_leg_strength","hip_mobility"])
add("assisted_pistol","辅助手枪蹲","Assisted Pistol Squat","legs","main",4,["single_leg_strength","ankle_mobility","balance"])
add("pistol_squat","手枪蹲","Pistol Squat","legs","milestone",5,["single_leg_strength","ankle_mobility","balance"],sources=["cc","og2","complete_calisthenics_2"])
add("shrimp_squat","虾式深蹲","Shrimp Squat","legs","side",5,["single_leg_strength","balance"])
add("advanced_shrimp","进阶虾式深蹲","Advanced Shrimp Squat","legs","side",6,["single_leg_strength","balance"])
add("skater_squat","滑冰蹲","Skater Squat","legs","side",4,["single_leg_strength","balance"])
add("single_leg_glute_bridge","单腿臀桥","Single-Leg Glute Bridge","legs","main",2,["posterior_chain","single_leg_strength"])
add("hamstring_slide","滑动腿弯举","Hamstring Slide","legs","main",3,["hamstring_strength","posterior_chain"],["sliders"])
add("assisted_nordic","辅助 Nordic","Assisted Nordic Curl","legs","main",4,["hamstring_strength"],["anchor"])
add("negative_nordic","Nordic 离心","Negative Nordic Curl","legs","main",5,["hamstring_strength"],["anchor"])
add("nordic_curl","Nordic Curl","Nordic Curl","legs","milestone",6,["hamstring_strength"],["anchor"],sources=["og2"])
add("calf_raise","单腿提踵","Single-Leg Calf Raise","legs","side",2,["calf_strength","ankle_capacity"])

# Human flag / miscellaneous fun branches
add("vertical_flag_prep","旗帜垂直准备","Vertical Flag Prep","human_flag","support",4,["lateral_core","push_pull_coordination"],["pole"])
add("tuck_flag","团身人体旗帜","Tuck Human Flag","human_flag","main",6,["lateral_core","push_pull_coordination"],["pole"],sources=["og2","complete_calisthenics_2"])
add("adv_tuck_flag","进阶团身旗帜","Advanced Tuck Human Flag","human_flag","main",7,["lateral_core","push_pull_coordination"],["pole"])
add("straddle_flag","分腿人体旗帜","Straddle Human Flag","human_flag","main",8,["lateral_core","push_pull_coordination"],["pole"])
add("human_flag","人体旗帜","Human Flag","human_flag","milestone",9,["lateral_core","push_pull_coordination"],["pole"],sources=["og2","complete_calisthenics_2"])
add("elbow_lever","肘水平","Elbow Lever","misc","side",4,["balance","core_control","wrist_capacity"])
add("reverse_plank","反向平板","Reverse Plank","misc","side",2,["posterior_chain","shoulder_extension_control"])
add("bridge","桥","Bridge","misc","side",5,["spinal_extension_control","shoulder_flexion","hip_extension"],flags=["lumbar_symptom_sensitive"],sources=["cc"])

abilities = [
    {"id":"horizontal_push","name_zh":"水平推力"},
    {"id":"vertical_push","name_zh":"垂直推力"},
    {"id":"horizontal_pull","name_zh":"水平拉力"},
    {"id":"vertical_pull","name_zh":"垂直拉力"},
    {"id":"straight_arm_push","name_zh":"直臂推力"},
    {"id":"straight_arm_pull","name_zh":"直臂拉力"},
    {"id":"straight_arm_support","name_zh":"直臂支撑"},
    {"id":"scapular_control","name_zh":"肩胛控制"},
    {"id":"compression","name_zh":"核心压缩"},
    {"id":"core_anti_extension","name_zh":"核心抗伸展"},
    {"id":"core_control","name_zh":"躯干控制"},
    {"id":"lateral_core","name_zh":"侧向核心"},
    {"id":"balance_inversion","name_zh":"倒立平衡"},
    {"id":"single_leg_strength","name_zh":"单腿力量"},
    {"id":"posterior_chain","name_zh":"后链"},
    {"id":"hamstring_strength","name_zh":"腘绳肌力量"},
    {"id":"ankle_mobility","name_zh":"踝背屈/踝活动度"},
    {"id":"hip_mobility","name_zh":"髋活动度"},
    {"id":"wrist_capacity","name_zh":"手腕承重适应"},
    {"id":"explosive_pull","name_zh":"爆发拉力"},
    {"id":"unilateral_push","name_zh":"单侧推力"},
    {"id":"unilateral_pull","name_zh":"单侧拉力"},
    {"id":"grip","name_zh":"握力"},
    {"id":"line_control","name_zh":"身体线条控制"}
]

def s(skill_id):
    return {"type":"skill_mastered","skill_id":skill_id}

def AND(*rules):
    return {"op":"and","rules":list(rules)}

def OR(*rules):
    return {"op":"or","rules":list(rules)}

unlock = {}

def set_rule(skill_id, rule):
    unlock[skill_id] = {"skill_id":skill_id, "rule":rule}

# Foundation ladders
set_rule("incline_pushup", s("wall_pushup"))
set_rule("pushup", OR(s("incline_pushup"), s("knee_pushup")))
set_rule("active_hang", s("dead_hang"))
set_rule("scap_pullup", s("active_hang"))
set_rule("split_squat", s("squat"))
set_rule("single_leg_glute_bridge", s("glute_bridge"))

# Push and OAP
set_rule("close_pushup", s("pushup"))
set_rule("diamond_pushup", s("pushup"))
set_rule("decline_pushup", s("pushup"))
set_rule("uneven_pushup", s("pushup"))
set_rule("archer_pushup", OR(s("uneven_pushup"), s("decline_pushup")))
set_rule("assisted_one_arm_pushup", s("archer_pushup"))
set_rule("one_arm_pushup", s("assisted_one_arm_pushup"))
set_rule("dip", AND(s("pushup"), s("support_hold")))
set_rule("straight_bar_dip", s("dip"))
set_rule("ring_dip", s("dip"))

# Planche
set_rule("planche_lean", AND(s("pushup"), s("support_hold")))
set_rule("pseudo_planche_pushup", AND(s("pushup"), s("planche_lean")))
set_rule("tuck_planche", OR(
    AND(s("planche_lean"), s("pseudo_planche_pushup")),
    AND(s("frog_stand"), s("support_hold"), s("planche_lean"))
))
set_rule("adv_tuck_planche", s("tuck_planche"))
set_rule("straddle_planche", s("adv_tuck_planche"))
set_rule("full_planche", s("straddle_planche"))

# Pull / OAP / MU
set_rule("jackknife_pullup", AND(s("body_row"), s("dead_hang")))
set_rule("half_pullup", s("jackknife_pullup"))
set_rule("pullup", OR(s("half_pullup"), AND(s("body_row"), s("scap_pullup"))))
set_rule("chest_to_bar", s("pullup"))
set_rule("high_pullup", s("chest_to_bar"))
set_rule("explosive_pullup", s("pullup"))
set_rule("archer_pullup", s("pullup"))
set_rule("towel_assisted_oap", s("archer_pullup"))
set_rule("assisted_oap", s("towel_assisted_oap"))
set_rule("one_arm_pullup", s("assisted_oap"))
set_rule("kipping_muscle_up", AND(s("pullup"), s("dip")))
set_rule("bar_muscle_up", AND(s("high_pullup"), s("straight_bar_dip")))
set_rule("strict_bar_muscle_up", AND(s("bar_muscle_up"), s("high_pullup")))

# Levers
set_rule("tuck_front_lever", AND(s("active_hang"), s("hollow_hold")))
set_rule("adv_tuck_front_lever", s("tuck_front_lever"))
set_rule("one_leg_front_lever", s("adv_tuck_front_lever"))
set_rule("straddle_front_lever", s("adv_tuck_front_lever"))
set_rule("full_front_lever", OR(s("one_leg_front_lever"), s("straddle_front_lever")))
set_rule("skin_the_cat", AND(s("dead_hang"), s("support_hold")))
set_rule("german_hang", s("skin_the_cat"))
set_rule("tuck_back_lever", AND(s("skin_the_cat"), s("german_hang")))
set_rule("adv_tuck_back_lever", s("tuck_back_lever"))
set_rule("straddle_back_lever", s("adv_tuck_back_lever"))
set_rule("full_back_lever", s("straddle_back_lever"))

# Handstand / HSPU
set_rule("wall_handstand", AND(s("pike_hold"), s("wrist_rock")))
set_rule("chest_to_wall_handstand", s("wall_handstand"))
set_rule("heel_pull", s("chest_to_wall_handstand"))
set_rule("freestanding_handstand_10s", OR(s("heel_pull"), s("crow_pose")))
set_rule("freestanding_handstand_30s", s("freestanding_handstand_10s"))
set_rule("pike_pushup", s("pushup"))
set_rule("elevated_pike_pushup", s("pike_pushup"))
set_rule("wall_hspu_partial", AND(s("elevated_pike_pushup"), s("wall_handstand")))
set_rule("wall_hspu", s("wall_hspu_partial"))
set_rule("freestanding_hspu", AND(s("wall_hspu"), s("freestanding_handstand_30s")))

# Compression routes
set_rule("tuck_support", s("support_hold"))
set_rule("tuck_lsit", OR(
    AND(s("tuck_support"), s("seated_compression_lift")),
    AND(s("support_hold"), s("hanging_knee_raise"))
))
set_rule("one_leg_lsit", s("tuck_lsit"))
set_rule("lsit", OR(s("one_leg_lsit"), AND(s("tuck_lsit"), s("seated_compression_lift"))))
set_rule("straddle_lsit", s("lsit"))
set_rule("vsit", AND(s("lsit"), s("seated_compression_lift")))
set_rule("manna", s("vsit"))
set_rule("hanging_knee_raise", AND(s("dead_hang"), s("hollow_hold")))
set_rule("hanging_leg_raise", s("hanging_knee_raise"))
set_rule("toes_to_bar", s("hanging_leg_raise"))
set_rule("kneeling_ab_wheel", s("plank"))
set_rule("full_ab_wheel", s("kneeling_ab_wheel"))
set_rule("dragon_flag", AND(s("hollow_hold"), s("reverse_plank")))
set_rule("press_to_handstand", AND(s("freestanding_handstand_10s"), OR(s("lsit"), s("straddle_lsit"))))

# Legs
set_rule("cossack_squat", s("squat"))
set_rule("assisted_pistol", AND(s("split_squat"), s("deep_squat_hold")))
set_rule("pistol_squat", s("assisted_pistol"))
set_rule("shrimp_squat", s("split_squat"))
set_rule("advanced_shrimp", s("shrimp_squat"))
set_rule("skater_squat", s("split_squat"))
set_rule("hamstring_slide", s("glute_bridge"))
set_rule("assisted_nordic", s("hamstring_slide"))
set_rule("negative_nordic", s("assisted_nordic"))
set_rule("nordic_curl", s("negative_nordic"))

# Human flag and misc
set_rule("vertical_flag_prep", AND(s("pullup"), s("side_plank")))
set_rule("tuck_flag", s("vertical_flag_prep"))
set_rule("adv_tuck_flag", s("tuck_flag"))
set_rule("straddle_flag", s("adv_tuck_flag"))
set_rule("human_flag", s("straddle_flag"))
set_rule("elbow_lever", AND(s("pushup"), s("wrist_rock")))

relations = [
    {"from":"dead_bug","to":"tuck_lsit","type":"alternative_route_support","note":"为腰椎敏感用户提供地面核心控制路线"},
    {"from":"bird_dog","to":"tuck_lsit","type":"alternative_route_support","note":"躯干控制支线；不是硬前置"},
    {"from":"seated_compression_lift","to":"lsit","type":"support"},
    {"from":"hanging_leg_raise","to":"lsit","type":"support","note":"可选，不作为唯一前置"},
    {"from":"hanging_leg_raise","to":"seated_compression_lift","type":"route_alternative","note":"都可服务核心压缩能力，但并非动作等价"},
    {"from":"side_plank","to":"human_flag","type":"support"},
    {"from":"full_back_lever","to":"full_planche","type":"support","note":"体操直臂力量相关，不设为硬前置"},
    {"from":"lsit","to":"press_to_handstand","type":"support"},
    {"from":"vsit","to":"press_to_handstand","type":"support"},
    {"from":"pullup","to":"tuck_front_lever","type":"support"},
    {"from":"scap_pullup","to":"tuck_front_lever","type":"support"},
    {"from":"straight_bar_dip","to":"bar_muscle_up","type":"support"},
    {"from":"chest_to_bar","to":"bar_muscle_up","type":"support"},
    {"from":"crow_pose","to":"freestanding_handstand_10s","type":"side_path"},
    {"from":"diamond_pushup","to":"one_arm_pushup","type":"side_path"},
    {"from":"cossack_squat","to":"pistol_squat","type":"support"},
    {"from":"skater_squat","to":"pistol_squat","type":"side_path"},
    {"from":"reverse_lunge","to":"assisted_pistol","type":"support"}
]

# Benchmarks are intentionally preliminary. They are not authoritative until evidence audit is complete.
candidate_gates = {
    "incline_pushup":{"mode":"reps","sets":3,"target":15},
    "pushup":{"mode":"reps","sets":3,"target":10},
    "body_row":{"mode":"reps","sets":3,"target":10},
    "dead_hang":{"mode":"hold_seconds","sets":1,"target":30},
    "active_hang":{"mode":"reps","sets":3,"target":8},
    "support_hold":{"mode":"hold_seconds","sets":1,"target":20},
    "hollow_hold":{"mode":"hold_seconds","sets":1,"target":30},
    "side_plank":{"mode":"hold_seconds_each_side","sets":1,"target":30},
    "squat":{"mode":"reps","sets":3,"target":15},
    "pullup":{"mode":"reps","sets":3,"target":5},
    "dip":{"mode":"reps","sets":3,"target":5},
    "wall_handstand":{"mode":"hold_seconds","sets":1,"target":30},
    "tuck_lsit":{"mode":"hold_seconds","sets":3,"target":10},
    "lsit":{"mode":"hold_seconds","sets":3,"target":15},
    "tuck_front_lever":{"mode":"hold_seconds","sets":3,"target":8},
    "tuck_planche":{"mode":"hold_seconds","sets":3,"target":5},
    "assisted_pistol":{"mode":"reps_each_side","sets":3,"target":8},
    "pistol_squat":{"mode":"reps_each_side","sets":1,"target":5}
}

benchmarks = []
for sk in skills:
    item = {
        "skill_id": sk["id"],
        "status": "draft_needs_verification",
        "quality_required": True,
        "candidate_gate": candidate_gates.get(sk["id"]),
        "source_ids": sk["source_tags"],
        "notes": "具体次数/秒数与动作质量标准需在 evidence audit 中逐条核证。"
    }
    benchmarks.append(item)

for name, obj in [
    ("skills.json", skills),
    ("abilities.json", abilities),
    ("unlock_rules.json", list(unlock.values())),
    ("relations.json", relations),
    ("benchmarks.json", benchmarks),
]:
    (DATA / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

print(f"skills={len(skills)} unlock_rules={len(unlock)} relations={len(relations)}")
