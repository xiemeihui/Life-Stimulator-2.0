#---习惯：先定义好，再运行代码-------(*^_^*)
#---定义初始角色面板------初始值---
class Person :
    def __init__(self,name):
        self.name         = name
        self.health       = 80
        self.intelligence = 70
        self.faction      = 20  #--势力--
        self.hatred       = 0  #--恨意--
#-----各个属性的增加减--控制取值在0~100间---
    def zhuangtai(self,health_add,intelligence_add,faction_add,hatred_add):
        self.health = max(0,min(100,self.health + health_add))
        self.intelligence = max(0,min(100,self.intelligence + intelligence_add))
        self.faction = max(0,min(100,self.faction + faction_add))
        self.hatred = max(0,min(100,self.hatred + hatred_add))
#-----展示状态模板------
    def show(self):
        print("------【当前状态】-------")
        print(f"------={name}--------")
        print(f"健康：{self.health}💗智力：{self.intelligence}💗"
              f"\n势力：{self.faction}💗恨意：{self.hatred}💗")
        print("------请留意数值噢------")
#----starting---
print("*" * 100)
print("*" * 100)
print("*" * 30 + " " * 8 + "✨准备好开启奇妙之旅了吗✨？" + " " * 8 + "*" *31)
#-----居中方法-----
starting = "💕让我们出发吧❤️"
print("*" * 30 + f"{starting: ^34}" + '*' * 30)
print("*" * 100)
print("*" * 100)
import time
import os    #--清屏
import turtle
import json #----存
import random
name = input("给自己取个名吧：")
print("你想体验的线路是：")
print("1.入宫不是勾心斗角 2.江湖不是打打杀杀")
#----- 选择路线-------
while True:
    try:
        road = int(input("你选择了：") )
        if road in [1,2] :
            break
        else:
            print("请从1,2中选择噢" )
    except valueError:
        print("错误❌请输入数字！！")
time.sleep(1)
if road == 1:
#----随机身份抽选-----命运----
    identities = ["高门弃子"]
    identy = random.choice(identities)
    print("---命运的齿轮转动……----")
    print(f"【你的身份是：】{identy}")
    #-----------开分支--------
#------高门弃子----崛起黑化吧----------------
    if identy=="高门弃子":
        shijian = input("你最喜欢什么季节：（春/夏/秋/冬）")
        if shijian == "春":
            print("万物复苏，哭啼声传来，对于你的出生没有人高兴。")
            print("只有母亲视你如珍宝")
        elif shijian == "夏":
            print("夏日炎炎，你出生了")
            print("人们都嫌弃你的哭啼声，烦如蝇虫丑蛙叫")
            print("世界上没有人欢迎你，除了你的母亲。")
        elif shijian == "秋":
            print("秋风萧瑟，刚出生的你很冷很冷")
            print("房间里只有母亲，她很虚弱，但是紧紧地抱着你")
        else:
            print("凛冬来临，窗外寒风萧瑟")
            print("你出生了，小小的你在母亲怀里，母亲闭着双眼……")
        print("你是家族中最不受宠的孩子，你和母亲住在最黑最破的房子里")
        time.sleep(2)
        #-----展示状态-1-----
        p = Person(name)
        p.show()
        print("在你三岁那年，因为营养不良和他人的欺负你生了一场大病,"
              "\n你看着母亲红红的眼，瘦弱的身影")
        time.sleep(2)
        print("母亲把身上唯一的吊坠戴在你脖子上，保佑你平平安安")
        while True:
            try:
                print("1.一声不吭，咬紧牙关，硬抗过去 \n2.叫母亲带我去看看吧，求医")
                action1=int(input("小小的你想："))
                if action1 in [1,2]:
                    break
                else:
                   print("请做有效选择噢")
            except ValuaError:
                print("只可输入数字噢")
        if action1 == 1:
            print("你把牙齿咬得发抖，在心里念着每个人的名字，靠着恨意吊住一口气")
            print("幸运是，你成功挺过去了")
            p.zhuangtai(-20,-5,0,10)
            p.show()
        else:
            print("母亲紧紧抱着你，没有钱\n她跪在家族门前，不断祈求着\n磕破了头，终于换来药")
            print("小小的你记着了这一切一切")
            time.aleep(2)
            print("手中紧紧握着母亲挂在你脖子上的吊坠")
            p.zhuangtai(-5,0,0,15)     #????????///???--------
            p.show()
        print("你慢慢长大，尽管所有人都不看好你\n甚至打压欺负你，但是你还有母亲鼓励你\n很快，你七岁了")
        qing_qizi1 = ["家族请来了先生教书","你偷偷趴在窗户外听","嫡子发现了你"
            ,"‘贱人生的种也配听课吗？’","全部人都看过来","眼里尽是不屑与嘲笑"]
        for qing1 in qing_qizi1 :
            time.sleep(2)
            print(qing1)
        print("那一刻，你没有看他们，你看着先生")
        while True:
            try:
                print("1.‘先生，您刚刚说敏而好学，不耻下问’"
                      "\n2.‘先生讲贤书，嫡兄却只学会狂吠’")
                action2=int(input("你说："))
#-----学习-决定自学还是师父带领------
                if action2 in [1,2]:
                    break
                else:
                    print("请做有效选择")
            except ValueError:
                print("请输入数字")
        if action2 == 1 :
            qing_qizi2 = ["说完，你无视嫡子的视线","朝先生深深鞠躬","先生看着你，眼中有欣赏",
             "‘以后，你就和我们一同上课吧’","于是你获得先生庇护","成功进入课堂学习"]
            for qing2 in qing_qizi2 :
                time.sleep(2)
                print(qing2)
            p.zhuangtai(0,5,5,-1)     #?????------????---??-??
            p.show()
            print("慢慢的学习下来，先生发现你尤其努力和有着极高的领悟能力")
            time.sleep(2)
            print("先生教了你许多，政治军事计谋，甚至人情世故")
            time.sleep(2)
#---------------十岁--------10-----10--
            print("10岁时，先生询问你是否想成为他的徒弟，唯一的亲传弟子")
            time.sleep(2)
#--------拜师----决定黑化分支-------
            action3 = ["你站在先生前注视着先生的眼睛","多年来的欺压让你很难相信除了母亲",
                       "先生的眼睛鉴定地注视着你","1.你点了点头，回复以眼神坚定","2.犹豫了下，你拒绝了"]
            for act3 in action3 :
                time.sleep(2)
                pritn(act3)
            while True :
                try:
                    act_3 = int(input("你的决定是："))
                    if act_3 in [1,2]:
                        break
                    else:
                        print("请做出你想的选择")
                except ValueError:
                    print("输入数字啊！大哥大姐们！？")
#--------同意拜师---遭遇背叛----黑化--
            if act_3 == 1 :
                print("先生欣慰地笑了笑")
                time.sleep(2)
                print("’那你以后就是我弟子了！叫声师父我听听")
                time.sleep(2)
                print("是！师父")
                qing3 = ["日渐一日，你跟着师父所学的越来越多","师父也越来越看重你","慢慢的你越来越信任师父"
                    ,"你第一次觉得在这吃人的高门里除了母亲","还有人在意着你"]
                for qing in qing3 :
                    time.sleep(2)
                    print(qing)
                p.zhuangtai(0,10,5,0)
                p.show()
                time.sleep(2)
            else:
                action4 = ["你感觉到先生的眼神多了一分你无法理解的情感","你还没来得及细想","先生便叹了口气",
                           "‘好嘞，先生我还得再加把劲’","争取早日收你为徒","你点点头","没有回话"]
                for qing4 in action4 :
                    time.sleep(2)
                    print(qing4)
                p.zhuangtai(0,10,0,0)
                p.show()
#---------十五岁--------15------15--------
            print("很快，你十五岁了")
            time.sleep(2)
            qing_qizi3 = ["你学到了很多知识","其他人依旧欺负你","你只默默承受着",
                          "不料，有天有个嫡子看到了你的吊坠","在你不注意时","抢了过来并扔在了房梁上"]
            for qing5 in qing_qizi3 :
                time.sleep(2)
                print(qing5)
            print("你无暇与他周旋，一心只想赶紧去把吊坠找到")
            time.sleep(2)
            print("嫡子带头拦住了你的去路")
            time.sleep(2)
            print("你无法挣脱")
            qing_qizi4 = ["天公不作美，下起了淅淅沥沥的小雨","你拼命躲开嫡子去找吊坠","却始终失败","‘不是，就一个破破烂烂的链子’",
                          "’至于如此封魔吗？‘","’砰‘’砰‘’砰‘","你凶狠地还击着","最后反倒被打得更伤痕累累",
                          "好久好久，似乎无趣了，他们离开了","你爬起来去找吊坠","雨愈下愈大"]
            qing_qizi5 = ["费劲爬上房梁","一直一直找到天黑","找到雨停","你翻了个底朝天","没有，没有","还是没有！！",
                          "你看着周遭一切","突然心平静了下来","你的脸颊上还挂着未干的泪痕","却感到从未有的平静"]
            for qing4 in qing_qizi4 :
                time.sleep(2)
                print(qing4)
            for qing5 in qing_qizi5 :
                time.sleep(2.5)
                print(qing5)
            p.zhuangtai(-10,5,0,15)
            p.show()
            qing_mama = ["晚上","母亲看到你哭红的双眼和新的伤痕","哽咽着轻声询问怎么了","你没有说话",
                         "母亲也发现了你脖子上的吊坠不见了","母亲紧紧地抱着你","是妈妈不好没有能力","不然就可以保护你免受欺负",
                         "母亲晚上照常给你揉着淤青","你感觉到一滴眼泪滴在了伤口上"]
            for qing in qing_mama :
                time.sleep(2)
                print(qing)
            time.sleep(2)
            print("也滴在了你的心上")
            time.sleep(2)
            print("一个想法在你脑海中浮现……")
            p.zhuangtai(5,4,0,2)
            p.show()
            time.sleep(2)
            print("让嫡子消失吧")
            time.sleep(2)
            print("这是他自己招惹的")
            time.sleep(2)
            print("第二天，你上完课后来到后山废弃器物室")
            qing_qizi6 = ["这里尽是生锈破碎的器物","你看了看","得选个趁手的","好杀的","喜欢的","你挑出来两个","1.裁纸刀","2.尖粗针"]
#---------第一次杀人-----黑化了-----------
            for qing6 in qing_qizi6 :
                time.sleep(2)
                print(qing6)
            while True:
                try:
                    action5 = int(input("让你更兴奋的是："))
                    if action5 in [1,2]:
                        break
                    else:
                        print("请选择趁手的工具")
                except ValueError:
                    print("请输入数字，数字！")
            qing_qizi7 = ["你知晓嫡子每次都会在傍晚经过长廊",
                              "只需等待一个时机","终于东风到了","你在嫡子反应过来之前将他敲晕",
                              "并拖到了后山上","过程些许不顺，但好歹做到了","你用粗绳将他捆，用抹布将他的嘴堵住","坐在一旁静静等待他醒来"]
#----------认识一个怪人------朋友----第一个势力------
            friend = ["在等待中","你突然听到不远的树后有细细簌簌的声响","谁在那？",
                      "你拿着工具朝那走去","‘哎--，别伤害我，我什么都没看到’","他说他是紫霄","你印象中并没有见过他",
                      "你冷漠地把他压倒在地上","抬手就想打晕","’别---，手下留情，你在忙吗？‘","’我可以帮你的‘",
                      "交个朋友噻，我也来后山办个人，我看你好久了，我挺喜欢你的","你顿了顿","1.抬手，砰，还是打晕放心",
                      "2.半信半疑，松开了他"]
            for qingg in friend :
                time.sleep(2)
                print(qingg)
            while True :
                try:
                    action6 = int(input("你决定："))
                    if action6 in [1,2]:
                        break
                    else:
                        print("无效选择")
                except ValueError:
                    print("请输入数字!!!")
            if action6 == 1 :
                print("还是打晕放心，谁知道靠不靠谱")
                time.sleep(2)
                print("这个人底细不明白，先绑着吧")
                time.sleep(2)
                print("小插曲过后，你继续等待")
                for qing7 in qing_qizi7 :
                    time.sleep(2)
                    print(qing7)
                if action5 == 1:
                    time.sleep(2)
                    print("终于醒来了啊，你想")
                    time.sleep(2)
                    print("你拿出裁纸刀开始了你的凌迟")
                    time.sleep(2)
                    print("无视嫡子的挣扎，整个过程让你感到轻松")
                else:
                    time.sleep(2)
                    print("听到声响，终于醒了啊")
                    time.sleep(2)
                    print("你拿起尖粗针")
                    time.sleep(2)
                    print("像木头人般一下一下猛戳着")
                time.sleep(2)
                print("没动静后，你将尸体扔下后山的悬崖底，哼着歌回家了")
                time.sleep(2)
                print("你完全忘记了那个紫霄……")
                p.zhuangtai(5,0,0,1)
                p.show()
            else:
                time.sleep(1)
                print("你能干什么")
                time.sleep(2)
                print("我怎么相信你")
                time.sleep(2)
                print("他指了指身后，我也刚杀了人，你现在也知道了，这可以吗？")
                time.sleep(2)
                print("你告诉紫霄关于嫡子的事情，紫霄接受程度也高，表示可以，你们一起等待着")
                if action5 == 1:
                    time.sleep(2)
                    print("终于醒来了啊，你想")
                    time.sleep(2)
                    print("你拿出裁纸刀开始了你的凌迟")
                    print("紫霄帮你磨着另一把")
                    time.sleep(2)
                    print("无视嫡子的挣扎，整个过程让你感到轻松")
                else:
                    time.sleep(2)
                    print("听到声响，终于醒了啊")
                    time.sleep(2)
                    print("你拿起尖粗针")
                    time.sleep(2)
                    print("像木头人般一下一下猛戳着")
                    print("紫霄在一旁，帮着擦拭血迹")
                time.sleep(2)
                print("之后，你们俩一起把尸体扔下后山的悬崖底下")
                time.sleep(2)
                print("离开前，紫霄递给你一把匕首，他说这个很适合你")
                time.sleep(2)
                print("你收下了，好东西不要白不要")
                p.zhuangtai(0,0,5,0)
                p.show()
            qing_qizi8 = ["在嫡子死后第二天","众人才发觉他消失了","一开始没人怀疑你","直到某个同样一直欺负过你的人指着你说",
                          "‘肯定是你，就因为打了你’","‘你心狠报复’","之后有人说在后山上看到了嫡子的腰饰",
                          "可能是遗落的，你想，大意了点","在挥动下，越来越多人认为是你","第一次干这种你没经验啊"]
            for qing8 in qing_qizi8 :
                time.sleep(2)
                print(qing8)
            time.sleep(2)
            print("不是你的话，你怎么证明")
            time.sleep(2)
            print("就在一筹莫展之际，先生来了")
            if act_3 == 1 :
                time.sleep(2)
                print("我可以证明")
                time.sleep(2)
                print("先生的话语落下，大家也就不了了之，继续寻找嫡子")
                qing_qizi9 = ["先生带着你来到长廊","手里举起一个东西","正是嫡子的腰饰","你做的事情，我都知道了",
                              "你略带震惊地看着他","作为你的师父，也理解你这么做的原因","尸体丢在后山不行",
                              "我移去了别处","师父的眼睛些许复杂","‘你这次行动太过鲁莽’"]
                for qing9 in qing_qizi9 :
                    time.sleep(2)
                    print(qing9)
                time.sleep(2)
                print("为师还想告诉你")
                time.sleep(2)
                print("如果是我，不会选择这么愚蠢的杀人方式")
            else:
                time.sleep(2)
                print("我可以证明")
                time.sleep(2)
                print("在先生的话语下，大家不再计较你，继续寻找嫡子")
                qing_qizi10 = ["先生叫住你","看向你的眼神复杂","‘是你做的吧’","‘后山下的尸体太明显了，我帮你再处理了",
                               "你有点震惊","‘你的手法近乎残忍，也很有勇气’","’我理解你这么做的原因",
                               "‘且欣赏你的血性’","现在要不要考虑下","做我徒弟吧","我会教你更多"]
                for qing10 in qing_qizi10 :
                    time.sleep(2)
                    print(qing10)
                time.sleep(2)
                print("这次，你没顾虑")
                time.sleep(2)
                print("是，师父")
#---------十八岁------18-----18-------
            print("时间飞快，十八岁的你更加强壮，你的知识更加扎实，师父也教了很多你想学的--杀人技法")
            time.sleep(2)
            p.zhuangtai(15,20,10,0)    #-----有朋友了哈---紫霄---发展一下朋友线🙃🦉🤬😈----
        else:
            qing_qizi3 = ["全场死寂","嫡子气得浑身发抖，眼神像把你千刀万剐","先生重重叹了口气",
                          "‘孺子不可教也’","当晚，你就被嫡子等人围殴辱骂","‘就你有本事！你连上课的资格都没有！",
                          "和你妈妈一样，没资格！","起初你没有回答，在听到妈妈后你奋起反抗，大不了鱼死网破！"]
            for qing3 in qing_qizi3 :
                time.sleep(2)
                print(qing3)
            p.zhuangtai(0,-10,0,0,10)
            print("晚上母亲给你擦着受伤的地方，教导你以后不要再打架了")
            time.sleep(2)
            print("母亲说她会担心的")
            p.zhuangtai(0,3,0,0,-5)

  #你现在在写生病后咬牙硬抗过去的那条分支，第一条路线，第一个剧情，写完全部第一个再写第二条
















