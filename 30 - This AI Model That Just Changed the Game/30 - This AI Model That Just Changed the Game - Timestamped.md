# 30 - This AI Model That Just Changed the Game — Timestamped transcript
Source: https://www.youtube.com/shorts/VCRmkLtjGrU · Status: AUDIO-VERIFIED (0 open flags)

[00:00] इस question को solve करने में मेरे 10,000 रुपये लग गये और यही same question इस AI model ने 25 रुपये में कर दिया।
[00:05] और अगर तुम भी software या apps बना रहे हो तो ये AI model तुम्हारे लाखों रुपये बचा देगा।
[00:08] और ये sponsored video बिल्कुल भी नहीं है।
[00:09] तो एक ऐसा AI model जो human से बात नहीं कर सकता, code नहीं लिख सकता, basically human interaction के लिए बना ही नहीं है, उसके पीछे सब इतना पागल क्यों हैं, अगले 1 मिनट में समझ जाओगे।
[00:17] मैं बात कर रहा हूँ TypeSafe के new model Jev की।
[00:19] और ChatGPT से ये model 400 times सस्ता है।
[00:21] बट ये इतना सस्ता और fast कैसे है, ये समझने से पहले तुम ये समझो कि एक normal LLM काम कैसे करता है।
[00:25] बहुत easy में समझाऊँगा।
[00:26] मान लो एक huge customer support system है जिसमें हर second हजारों customers के messages आ रहे हैं।
[00:31] और इन हजारों messages में से एक message ऐसा है जिसमें customer को payment से related कोई issue है।
[00:35] अब मैं अपने system को मान लो तीन questions पूछता हूँ।
[00:37] क्या ये problem fraud है?
[00:38] क्या ये problem urgent है?
[00:39] और ये particular problem किस team को forward करनी चाहिए?
[00:41] अब देखो देने के लिए Claude भी इसका answer दे देगा।
[00:43] बट Claude बना है language generate करने के लिए।
[00:45] So if I ask कि which team should handle this particular problem, तो Claude इसका answer दे देगा बट word by word prediction से।
[00:50] For example, Claude कुछ ऐसा answer देगा, "The payment team should..." और ये तब तक next token predict करता रहेगा जब तक कि ये पूरा answer generate ना कर दे।
[00:57] And इसे कहते हैं autoregressive generation।
[00:59] और to be honest, इसमें कोई दिक्कत नहीं है।
[01:01] In fact, this is the reason ये models इतने ज्यादा flexible होते हैं।
[01:03] Claude जैसे models तुम्हारे लिए email लिख देंगे, at the same time तुम्हें physics समझा देंगे, तुम्हारे लिए code लिख देंगे।
[01:07] बट वापस आ जाओ मेरे customer support वाली problem पे।
[01:09] इसमें मैंने तीन simple question पूछे थे कि ये problem कौनसी team को forward करना है, क्या ये problem fraud है, क्या ये problem urgent है?
[01:15] अब देखो इतना simple answer देने के लिए model को पूरी conversation बार-बार process करनी पड़ती है just because उसको next token predict करना है।
[01:21] And इसमें बहुत फालतू के tokens और time waste होता है।
[01:23] और यहाँ आते हैं Jev जैसे model।
[01:25] अब Jev को मैं ये तीन question एक साथ पूछता हूँ।
[01:27] अब ये देखो Jev का answer: payment 91%, urgent 72%, fraud 2%।
[01:31] ये model explanation के लिए बना ही नहीं है।
[01:33] ये decision model है।
[01:34] So instead of writing an explanation, ये model मुझे probability score देता है जो मेरा software आसानी से पढ़ सकता है।
[01:38] अब ये revolutionary क्यों है ये समझो।
[01:40] देखो तुमने AI agent, AI agent बहुत ज्यादा सुना होगा।
[01:42] आज एक AI agent को hundreds and thousands of decisions लेने पड़ते हैं।
[01:45] और अगर मैं ChatGPT या Claude जैसे AI models use करता हूँ, तो ये models fast decision making के लिए बने ही नहीं हैं, ऊपर से ये expensive हैं।
[01:51] बट क्योंकि Jev जैसे models long-form reasoning करते ही नहीं हैं, ये बने ही decision making के लिए हैं।
[01:55] इसलिए अब 5,000, 10,000 AI agents चलाना effective और efficient हो गया है।
[01:59] दूसरा, जब एक AI agent हमारा browser use करता है तो उसको micro-decisions लेने पड़ते हैं, वो भी बहुत जल्दी-जल्दी।
[02:04] And Jev-based AI agents इसमें बहुत fast और effective हैं।
[02:06] बट हाँ एक बात है कि Jev जैसे models ने AI software में endless possibilities open कर दी हैं।
[02:10] क्योंकि इससे पहले अगर AI को एक software में हजारों, लाखों decision एक बार में लेने पड़ते थे, तो वो पहला एक तो slow होते थे और दूसरा बहुत expensive होते थे।
[02:18] क्योंकि Claude और ChatGPT इस काम के लिए बने ही नहीं थे।
[02:20] ये models human interactions के लिए बने थे।
[02:22] And Jev exact इसी use case के लिए बना है।
[02:24] बट हाँ इस बात को समझो कि ये AI model इंसानों से बात करने के लिए नहीं बना, ये software से बात करने के लिए बना है।
[02:28] इसलिए तुम इसको ChatGPT या Claude से compare नहीं करोगे क्योंकि ये reasoning models हैं और Jev एक decision model है।
[02:33] बट जल्दी ही OpenAI और Anthropic भी इस line में आने वाले हैं।
[02:35] बाकी तुम्हारा क्या सोचना है, comments में बता देना।
