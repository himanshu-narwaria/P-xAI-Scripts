# 03 - The Biggest Problem with AI Context Rot RLM RAG — Timestamped transcript
Source: https://www.youtube.com/shorts/Z9qSpNAuzRQ · Status: AUDIO-VERIFIED (0 open flags)

[00:00] भाई, ये चारों तुम्हें मुँह मांगा पैसा दे देंगे अगर AI की इस एक problem को solve कर दिया।
[00:03] पिछले 5 साल से इनसे ये एक problem solve नहीं हो रही।
[00:05] Problem ये है कि ChatGPT और Claude को जितना information देते हैं, ये उतना बेवकूफ होते जाते हैं।
[00:09] इस limitation के बारे में AI companies तुम्हें ज्यादा नहीं बताती क्योंकि उनको ये models तुम्हें बेचने हैं।
[00:13] पर ये problem अभी तक solve क्यों नहीं हुई, ये समझने से पहले तुम ये समझो problem है क्या।
[00:17] अब मान लो तुमने ChatGPT या Claude को बहुत सारी PDFs, prompts या instructions दे दिये।
[00:21] ये सब कुछ इनके context window में जाता है और इसको AI की एक memory की तरह समझो।
[00:24] और जितना इस window में एक बार में fit हो जाता है, बस उतने ही data के साथ AI एक time पे reason कर सकता है।
[00:29] But problem तब आती है जब तुम AI को इतना सारा data दे देते हो, ये सोच के कि जितना ज्यादा data दूंगा उतना ज्यादा smart होता जाएगा।
[00:35] जबकि होता उल्टा है।
[00:35] तुम इसकी context window जितनी ज्यादा भरते जाओगे, इनके answers की quality उतना ज्यादा गिरती जाएगी।
[00:39] और technical terms में इसी को Context Rot कहते हैं।
[00:42] अब तुमने सुना होगा कि ये AI companies model launch पे बड़ी proudly बोलती हैं कि हमारे model की context window तो 10 लाख है।
[00:47] और एक test करके prove भी करके दिखा देंगी।
[00:49] इस test को कहते हैं Needle in a Haystack test।
[00:51] और यही सबसे बड़ी marketing trick है, समझाता हूँ कैसे।
[00:53] इस test में ये क्या करते हैं, एक छोटी सी line एक बड़े text में छुपा देते हैं और AI को कहते हैं ढूंढो।
[00:57] और AI इसे ढूंढ भी लेता है।
[00:58] But इसमें catch ये है कि AI को इस test में सोचना नहीं पड़ता।
[01:00] AI बस मिलते-जुलते words को search करके match कर देता है।
[01:03] But real world ऐसे काम नहीं करता।
[01:04] Real world में तुम expect करते हो कि मैं सारा data AI को दूँ और वो reason करके मुझे answers दे।
[01:08] अब AI को एक बीमारी और है।
[01:09] ये एक PDF का top और bottom part तो याद रखेगा, पर बीच वाला भूल जाएगा।
[01:12] और इस problem को technical language में कहते हैं Lost in the Middle problem।
[01:15] अब इस बात को समझो कि Context Rot कोई bug नहीं है कि कोई engineer आके इसको code से patch कर देगा।
[01:19] ये इसके Transformer architecture की problem है।
[01:21] अब Context Rot को solve तो नहीं, but manage करने के काफी तरीके हैं।
[01:23] उनमें से सबसे famous तरीका है RAG।
[01:25] और 2026 का सबसे advanced तरीका Recursive Language Model।
[01:28] अब video लंबी हो जाएगी, इसलिए YouTube पे एक detailed video बनाई है।
