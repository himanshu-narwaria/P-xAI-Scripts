# 24 - AI Apps are Getting Hacked Use these prompts to fix it — Timestamped transcript
Source: https://www.youtube.com/shorts/8vl61ok6dlE · Status: AUDIO-VERIFIED (0 open flags)

[00:00] भाई AI से apps मत बनाओ अगर तुम्हें security का basic समझ नहीं आता।
[00:03] भाई 2 घंटे में AI से app तो बना लोगे, लेकिन एक छोटी सी गलती की वजह से या तो hack हो जाओगे, या फिर तुम्हारे नाम पे 3-4 लाख का bill आ जाएगा।
[00:09] मैंने तुम्हारे लिए एक security document बनाया है।
[00:11] और मैं एक random person नहीं हूँ जो कल vibe coding सीख के तुम्हें आज बता रहा है।
[00:13] पिछले 7 साल से software में हूँ, Fintech, US Government, Web3, Game Design सब करके बता रहा हूँ तुम्हें।
[00:17] तुम किसी भी vibe coding application में हो, इस prompt को डाल सकते हो।
[00:20] पर अंधेरे में तीर चलाने से पहले basic समझ लो।
[00:22] मान लो तुम्हारा application ChatGPT या Claude जैसे services को use करता है।
[00:25] Make sure करना तुम्हारी API key कहीं code में exposed तो नहीं है क्योंकि hackers के bot 24 घंटे GitHub scan करते हैं।
[00:31] 5 मिनट में तुम्हारी API key pick कर लेंगे।
[00:32] और तुम्हें पता तब चलेगा जब तुम्हारे नाम पे 4-5 लाख का bill आएगा।
[00:35] ये पहला prompt तुम्हारा codebase scan करेगा और इसको fix करेगा।
[00:38] अब मान लो तुम्हारे app में 500 users ने अपना username, password सब कुछ दिया।
[00:41] ये sensitive data कभी-कभी logs में या third-party services को भी चले जाता है।
[00:45] एक leak में users का trust तो जाएगा, और legal problems होगी वो अलग।
[00:48] Prompt 2 track करेगा कि user का data कहाँ-कहाँ जा रहा है और जहाँ नहीं होना चाहिए वहाँ से remove करेगा।
[00:52] और तीसरी बात भाई, errors पे ध्यान दो।
[00:54] For example, मान लो तुम्हारी app live है और crash हो गयी।
[00:56] Error screen पे database का नाम और file path जैसी चीजें expose हो जाती हैं।
[00:59] Normal user के लिए बकवास है। लेकिन एक hacker के लिए तुम्हारे system का map है।
[01:03] और इसी में एक और चीज, sign up पे अगर तुमने rate limit नहीं लगाई, तो रातों-रात bots 10,000 fake accounts बना लेंगे।
[01:08] अब ये Prompt 3 deploy से पहले सब कुछ check करता है। Error handling, rate limit, सब कुछ।
[01:11] अब चौथा point, अगर तुम्हारे app में payments है तो ध्यान से सुनो।
[01:14] अब मान लो तुम अपने product या service को 999 का बेच रहे हो।
[01:17] Hacker के लिए 2 मिनट का काम है उस 999 को 1 रुपये करना।
[01:19] और अगर price calculation client side से है तो server accept भी कर लेगा।
[01:22] Simple rule है, पैसे का calculation हमेशा server side से।
[01:25] अब ये Prompt 4 तुम्हारी payment, auth और inputs को deeply audit करेगा।
[01:28] अब पाँचवाँ point, launch से पहले अपने app को एक attacker की नजर से देखो।
[01:31] Vibe coders इतनी silly mistakes करते हैं। एक simple सा experiment करना।
[01:34] Login के बाद URL होता है /user/123।
[01:37] अब 123 को 124 करना, किसी और user का data दिखने लग जाएगा।
[01:40] इस level की silly mistake।
[01:41] मतलब तुम्हारे apps easily hackable हैं, बस किसी की नजर नहीं पड़ी अभी तक।
[01:44] ये Prompt 5 ऐसे 7 angles से तुम्हारे apps को test करता है।
[01:47] और इस security doc के लिए मेरे को follow करने की जरूरत नहीं है।
[01:49] मुझे follow तभी करना अगर तुम्हें मेरा content genuinely पसंद है।
[01:51] वरना इस doc का link तो तुम्हें मेरे bio में भी मिल जाएगा।
[01:53] तो यार मैं ऐसी videos बनाता रहता हूँ जो इस tech और AI के chaos में तुम्हारी बहुत ज्यादा help कर सकती हैं, तो भाई follow नहीं किया तो follow कर लेना।
