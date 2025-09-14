# from __future__ import annotations
# import sys, subprocess, re, argparse
# from typing import Dict, Tuple, Optional

# # ---------------------------
# # Best-effort auto-installer (only if missing)
# # ---------------------------
# def ensure(pkg_import: str, pip_name: Optional[str] = None):
#     try:
#         return __import__(pkg_import)
#     except Exception:
#         pip_pkg = pip_name or pkg_import
#         print(f"[i] Installing missing dependency: {pip_pkg} ...")
#         subprocess.check_call([sys.executable, "-m", "pip", "install", pip_pkg])
#         return __import__(pkg_import)

# def ensure_transformers():
#     try:
#         return __import__("transformers")
#     except Exception:
#         print("[i] Installing transformers ...")
#         subprocess.check_call([sys.executable, "-m", "pip", "install", "transformers>=4.41"])
#         return __import__("transformers")

# def ensure_torch_cpu():
#     try:
#         return __import__("torch")
#     except Exception:
#         print("[i] Installing torch (CPU) ...")
#         subprocess.check_call([sys.executable, "-m", "pip", "install", "torch"])
#         return __import__("torch")

# # Core deps (import, install only if missing)
# torch = ensure_torch_cpu()
# transformers = ensure_transformers()
# _ = ensure("argostranslate", "argostranslate")

# # Optional API deps (only when --serve used)
# FASTAPI_AVAILABLE = True
# try:
#     fastapi = __import__("fastapi")
#     uvicorn = ensure("uvicorn", "uvicorn")
#     pydantic = ensure("pydantic", "pydantic")
#     from fastapi import FastAPI
#     from fastapi.middleware.cors import CORSMiddleware
#     from pydantic import BaseModel

#     # >>> ADD THESE LINES <<<
#     from typing import Optional

#     class AskIn(BaseModel):
#         question: str
#         target_lang: str = "en"

#     class AskOut(BaseModel):
#         answer: str
#         language: str
#         source_title: Optional[str] = None
#     # <<< ADD UNTIL HERE <<<

# except Exception:
#     FASTAPI_AVAILABLE = False


# from transformers import pipeline
# import argostranslate.package as argos_pkg
# import argostranslate.translate as argos_trans

# # ---------------------------
# # Config
# # ---------------------------
# DEFAULT_SRC_LANG = "en"
# NOT_ALLOWED_MSG_EN = "I can only answer questions related to the Mahabharata epic and Hindu mythology. Please ask about characters, events, or teachings from the Mahabharata."

# LANG_OPTIONS: Dict[str, str] = {
#     "English (en)": "en",
#     "Hindi (hi)": "hi",
#     "Tamil (ta)": "ta",
#     "Telugu (te)": "te",
#     "Bengali (bn)": "bn",
#     "Marathi (mr)": "mr",
#     "Kannada (kn)": "kn",
#     "Gujarati (gu)": "gu",
#     "Punjabi (pa)": "pa",
#     "Malayalam (ml)": "ml",
#     "Urdu (ur)": "ur",
#     "French (fr)": "fr",
#     "Spanish (es)": "es",
#     "German (de)": "de",
#     "Arabic (ar)": "ar",
#     "Russian (ru)": "ru",
#     "Japanese (ja)": "ja",
#     "Chinese (zh)": "zh",
# }
# DEFAULT_LANG_NAME = "English (en)"

# # ---------------------------
# # Comprehensive Mahabharata Knowledge Base
# # ---------------------------
# MAHA_MASTER_EN = """
# The Mahabharata, attributed traditionally to Vyasa (Krishna Dvaipayana, also called Vedavyasa), is one of the two major Sanskrit epics of ancient India. It narrates the Kuru dynasty's lineage, the rivalry of the Pandavas and Kauravas, the dice game, exile, the 18-day Kurukshetra war, Krishna's Bhagavad Gita discourse to Arjuna, the fall of great warriors like Bhishma, Drona, and Karna, Ashvatthama's night raid, Yudhishthira's coronation, and the final ascent.

# The epic begins with an invocation to the divine beings Narayana, Nara, and Saraswati, before the story of 'Jaya' is told. Sauti, son of Lomaharshana, begins narrating the Mahabharata to the sages in the Naimisha forest. The sages, gathered at a great sacrifice, expressed their desire to hear ancient stories of wisdom and righteousness.

# The Mahabharata, with 100,000 verses, is the distilled wisdom of the scriptures and conveys deep philosophical truths. It is believed to grant the four aims of life to those who read or hear it with devotion. Vyasa composed the Mahabharata and taught it to his disciple Vaishampayana, who then shared it at a royal event.

# King Janamejaya held a snake sacrifice to avenge his father's death by serpent bite. Vaishampayana recited the full Mahabharata at the grand snake sacrifice. The epic covers a wide range of characters—human and divine—within a single grand story.

# The story begins with the ancestry of the Bharata race, tracing their lineage and noble deeds. It tells of kings who upheld dharma, and others who fell due to pride, anger, or deceit. Through stories of love, betrayal, valor, and loss, the epic mirrors the struggles of human life.

# The Pandavas and Kauravas are born into the Kuru line, destined to clash in war. Envy and ambition spark a power struggle for the throne of Hastinapura. Despite efforts by elders to preserve peace, destiny moves events toward war.

# Drona becomes the martial teacher of both the Pandavas and Kauravas. Arjuna surpasses all in skill, earning Drona's admiration. Duryodhana befriends Karna to rival Arjuna's strength. Tensions in the kingdom rise as rivalry intensifies.

# The Pandavas grew popular for their virtue and bravery. Duryodhana becomes anxious about the Pandavas' growing influence. Shakuni advises Duryodhana to plot against the Pandavas. A deadly trap is set for the Pandavas in the form of a lacquer palace.

# Vidura's subtle warning helps the Pandavas escape the plot. The Pandavas flee through a tunnel before the fire consumes the palace. The Pandavas are presumed dead, and Duryodhana feels victorious. The Pandavas live incognito in the forest with their mother.

# In exile, the Pandavas grow wiser through encounters with sages. Though challenges awaited, the Pandavas were destined for greatness. The Pandavas arrive in Ekachakra and decide to stay hidden there. While in hiding, the Pandavas serve the people and live humbly.

# The town of Ekachakra lived in fear of the demon Bakasura. Bhima decides to face Bakasura to save their host's family. Bhima slays Bakasura and saves the people of Ekachakra. Bhima's deed spreads their fame, but their identity stays hidden.

# Word spreads of Draupadi's swayamvara, attracting attention across kingdoms. The Pandavas decide to attend Draupadi's swayamvara in disguise. Arjuna wins Draupadi at the swayamvara by his archery skill. Draupadi's marriage to the Pandavas marks the beginning of their return to power.

# The epic's greatness lies not just in war, but in the lessons it imparts to the soul. The Mahabharata is said to contain all knowledge—nothing is beyond it. Sages have long turned to the Mahabharata for spiritual guidance. The teachings of the epic purify the soul like holy waters.

# One verse of deep meaning can elevate a soul above suffering. The Mahabharata enlightens those who listen with faith and sincerity. Listening to the Mahabharata with faith brings spiritual merit and wisdom. The Mahabharata is considered equivalent to the Vedas in spiritual authority.

# The epic offers insights into ethics, governance, philosophy, and social duties. Even divine beings revere the Mahabharata, recognizing its universal wisdom. The epic repeatedly explores the tension between moral duty and individual desires. Every individual contributed to the story destined to unfold.

# Kurukshetra was inevitable, driven by moral dilemmas and betrayals. The Mahabharata's wisdom extends far beyond the battlefield. Sauti affirms the timeless relevance of the Mahabharata. Sauti vows to deliver Vyasa's story in full and in truth.

# The sages sat in quiet reflection, ready to receive the wisdom of the epic. The telling of the epic begins—vast, deep, and boundless like the sea. The Mahabharata enlightens those who listen with faith and sincerity. The epic's verses shine like the sun, dispelling the darkness of ignorance for those who hear it with devotion.
# """.strip()

# # ---------------------------
# # Comprehensive Mahabharata Q&A Database
# # ---------------------------
# FACT_OVERRIDES = [
#     # Author and composition
#     (re.compile(r"\b(who\s+wrote|who\s+is\s+the\s+author\s+of)\s+(the\s+)?maha?bha?ra?tha?\b", re.I),
#      "Vyasa (Krishna Dvaipayana, also called Vedavyasa) is traditionally credited as the author/compiler of the Mahabharata."),
#     (re.compile(r"\b(author)\b.*\bmaha?bha?ra?tha?\b", re.I),
#      "Vyasa (Krishna Dvaipayana, Vedavyasa) is traditionally regarded as the author/compiler of the Mahabharata."),
    
#     # Main characters
#     (re.compile(r"\b(who\s+are\s+the\s+pandavas|pandavas)\b", re.I),
#      "The Pandavas are the five sons of King Pandu: Yudhishthira (eldest), Bhima, Arjuna, Nakula, and Sahadeva. They are the heroes of the Mahabharata."),
#     (re.compile(r"\b(who\s+are\s+the\s+kauravas|kauravas)\b", re.I),
#      "The Kauravas are the hundred sons of King Dhritarashtra, led by Duryodhana. They are the antagonists in the Mahabharata."),
#     (re.compile(r"\b(who\s+is\s+krishna|krishna)\b", re.I),
#      "Krishna is the eighth avatar of Vishnu, who serves as Arjuna's charioteer and guide during the Kurukshetra war. He delivers the Bhagavad Gita to Arjuna."),
#     (re.compile(r"\b(who\s+is\s+arjuna|arjuna)\b", re.I),
#      "Arjuna is the third Pandava, known as the greatest archer. He is the recipient of the Bhagavad Gita from Krishna and plays a central role in the Kurukshetra war."),
#     (re.compile(r"\b(who\s+is\s+bhishma|bhishma)\b", re.I),
#      "Bhishma is the granduncle of both Pandavas and Kauravas, known for his vow of celibacy and his role as the commander of the Kaurava army."),
#     (re.compile(r"\b(who\s+is\s+drona|drona)\b", re.I),
#      "Drona is the royal preceptor who taught archery to both Pandavas and Kauravas. He becomes the commander of the Kaurava army after Bhishma's fall."),
#     (re.compile(r"\b(who\s+is\s+karna|karna)\b", re.I),
#      "Karna is the eldest son of Kunti and Surya, raised by a charioteer. He is Duryodhana's closest friend and a formidable warrior who fights for the Kauravas."),
#     (re.compile(r"\b(who\s+is\s+draupadi|draupadi)\b", re.I),
#      "Draupadi is the common wife of all five Pandavas, known for her beauty and intelligence. She plays a crucial role in the dice game incident."),
    
#     # Key events
#     (re.compile(r"\b(what\s+is\s+the\s+bhagavad\s+gita|bhagavad\s+gita)\b", re.I),
#      "The Bhagavad Gita is a 700-verse Hindu scripture that is part of the Mahabharata. It contains a conversation between Prince Arjuna and Krishna, who serves as his charioteer."),
#     (re.compile(r"\b(what\s+is\s+the\s+kurukshetra\s+war|kurukshetra\s+war)\b", re.I),
#      "The Kurukshetra War is the central conflict of the Mahabharata, fought between the Pandavas and Kauravas for 18 days on the battlefield of Kurukshetra."),
#     (re.compile(r"\b(what\s+is\s+the\s+dice\s+game|dice\s+game)\b", re.I),
#      "The dice game is a crucial event where Yudhishthira gambles away his kingdom, brothers, and even Draupadi to the Kauravas, leading to the Pandavas' 13-year exile."),
#     (re.compile(r"\b(what\s+is\s+the\s+exile|exile)\b", re.I),
#      "The Pandavas were exiled for 13 years (12 years in the forest and 1 year incognito) after losing everything in the dice game to the Kauravas."),
    
#     # Philosophical concepts
#     (re.compile(r"\b(what\s+is\s+dharma|dharma)\b", re.I),
#      "Dharma in the Mahabharata refers to righteous duty, moral law, and the path of righteousness. It is a central theme throughout the epic."),
#     (re.compile(r"\b(what\s+is\s+karma|karma)\b", re.I),
#      "Karma refers to the law of cause and effect, where every action has consequences. It is a fundamental concept in the Mahabharata's philosophy."),
    
#     # Specific battles and events
#     (re.compile(r"\b(how\s+did\s+karna\s+die|karna\s+death)\b", re.I),
#      "Karna died on the 17th day of the Kurukshetra war when his chariot wheel got stuck in the mud and Arjuna killed him while he was defenseless."),
#     (re.compile(r"\b(how\s+did\s+bhishma\s+die|bhishma\s+death)\b", re.I),
#      "Bhishma was mortally wounded by Arjuna on the 10th day of the war using Shikhandi as a shield, and he chose to die on the bed of arrows."),
#     (re.compile(r"\b(how\s+did\s+drona\s+die|drona\s+death)\b", re.I),
#      "Drona was killed when Yudhishthira lied about Ashwatthama's death, causing Drona to lay down his weapons in grief, after which Dhrishtadyumna beheaded him."),
    
#     # General Mahabharata questions
#     (re.compile(r"\b(what\s+is\s+the\s+mahabharata|mahabharata)\b", re.I),
#      "The Mahabharata is one of the two major Sanskrit epics of ancient India, containing over 100,000 verses. It tells the story of the Kuru dynasty and the great war between Pandavas and Kauravas."),
#     (re.compile(r"\b(how\s+long\s+is\s+the\s+mahabharata|mahabharata\s+length)\b", re.I),
#      "The Mahabharata contains over 100,000 verses, making it one of the longest epic poems in the world. It is approximately 1.8 million words long."),
# ]

# # ---------------------------
# # Gate (Mahabharata-only)
# # ---------------------------
# class MahabharataGate:
#     def __init__(self):
#         self.kw = re.compile(
#             r"\b(mahabharata|mahabaratha|mahabharat|pandava|kaurava|kurukshetra|bhishma|drona|karna|"
#             r"krishna|arjuna|yudhishthira|bhima|nakula|sahadeva|draupadi|duryodhana|ashvatthama|"
#             r"vyasa|indraprastha|hastinapura|gita|bhagavad\s*gita|dharma|karma|exile|dice\s*game|"
#             r"swayamvara|bakasura|vidura|shakuni|kunti|gandhari|dhritarashtra|pandu|"
#             r"janamejaya|vaishampayana|sauti|naimisha|bharata|kuru|hastinapura|"
#             r"ekachakra|lacquer\s*house|lakshagriha|shikhandi|dhrishtadyumna|"
#             r"epic|mythology|hindu|vedas|sanskrit|ancient\s*india|indian\s*epic)\b",
#             re.I
#         )
#     def is_mahabharata(self, question: str) -> bool:
#         return bool(self.kw.search(question or ""))

# # ---------------------------
# # Simple retriever from in-memory paragraph
# # ---------------------------
# class ParagraphRetriever:
#     def __init__(self, paragraph: str):
#         self.text = paragraph
#         # Split into sentences and create a more sophisticated search
#         self.sentences = re.split(r'(?<=[\.\!\?])\s+', self.text)
        
#     def retrieve(self, question: str, max_chars: int = 900) -> str:
#         q = (question or "").lower()
#         keywords = re.findall(r"[a-zA-Z]+", q)
        
#         # Enhanced scoring system
#         scored = []
#         for s in self.sentences:
#             sl = s.lower()
#             score = 0
            
#             # Basic keyword matching
#             for k in keywords:
#                 if k in sl:
#                     score += 1
#                     # Bonus for exact word matches
#                     if re.search(r'\b' + re.escape(k) + r'\b', sl):
#                         score += 2
            
#             # Bonus for character names and important terms
#             important_terms = ['pandava', 'kaurava', 'krishna', 'arjuna', 'bhishma', 'drona', 'karna', 
#                              'draupadi', 'duryodhana', 'vyasa', 'kurukshetra', 'bhagavad gita', 'dharma']
#             for term in important_terms:
#                 if term in sl:
#                     score += 1
            
#             scored.append((score, s))
        
#         # Sort by score (descending)
#         scored.sort(key=lambda x: x[0], reverse=True)
        
#         chosen, total = [], 0
#         for sc, s in scored:
#             if sc <= 0 and chosen:
#                 break
#             if total + len(s) + 1 > max_chars and chosen:
#                 break
#             chosen.append(s)
#             total += len(s) + 1
        
#         if not chosen:
#             # Fallback to first few sentences
#             chosen = self.sentences[:3]
        
#         ans = " ".join(chosen).strip()
#         if len(ans) > max_chars:
#             ans = ans[:max_chars].rsplit(" ", 1)[0] + " ..."
        
#         return ans

# # ---------------------------
# # Rephraser (lightweight)
# # ---------------------------
# class Rephraser:
#     def __init__(self):
#         self.pipe = None
#         self._init_pipe()
#     def _init_pipe(self):
#         try:
#             try:
#                 self.pipe = pipeline("text2text-generation", model="ramsrigouthamg/t5_paraphraser", max_new_tokens=196)
#             except Exception:
#                 self.pipe = pipeline("text2text-generation", model="t5-small", max_new_tokens=196)
#         except Exception:
#             self.pipe = None
#     def paraphrase(self, context_answer: str, question: str) -> str:
#         if not context_answer.strip() or self.pipe is None:
#             return context_answer
#         try:
#             prompt = f"Paraphrase to directly answer.\nQ: {question}\nA: {context_answer}\nParaphrase:"
#             out = self.pipe(prompt, do_sample=False, num_beams=4)
#             txt = out["generated_text"].strip()
#             txt = re.sub(r"(?i)^paraphrase:\s*", "", txt).strip()
#             return txt or context_answer
#         except Exception:
#             return context_answer

# # ---------------------------
# # Translator (Argos Translate, EN->XX only)
# # ---------------------------
# class Translator:
#     def __init__(self):
#         self.cache_installed = set()
#         try:
#             argos_pkg.update_package_index()
#         except Exception:
#             pass
#     def _ensure_pair(self, src: str, tgt: str) -> bool:
#         if src == tgt:
#             return True
#         key = f"{src}->{tgt}"
#         if key in self.cache_installed:
#             return True
#         try:
#             available = argos_pkg.get_available_packages()
#             matches = [p for p in available if p.from_code == src and p.to_code == tgt]
#             if not matches:
#                 installed = argos_pkg.get_installed_packages()
#                 ok = any(p.from_code == src and p.to_code == tgt for p in installed)
#                 if ok: self.cache_installed.add(key)
#                 return ok
#             pkg = matches
#             path = pkg.download()
#             argos_pkg.install_from_path(path)
#             self.cache_installed.add(key)
#             return True
#         except Exception:
#             try:
#                 installed = argos_pkg.get_installed_packages()
#                 ok = any(p.from_code == src and p.to_code == tgt for p in installed)
#                 if ok: self.cache_installed.add(key)
#                 return ok
#             except Exception:
#                 return False
#     def translate(self, text: str, src_lang: str, tgt_lang: str) -> str:
#         if not text.strip():
#             return ""
#         if tgt_lang == src_lang or tgt_lang == "en":
#             return text
#         if src_lang != "en":
#             src_lang = "en"
#         if not self._ensure_pair(src_lang, tgt_lang):
#             return text
#         try:
#             return argos_trans.translate(text, src_lang, tgt_lang)
#         except Exception:
#             return text

# # ---------------------------
# # Orchestrator
# # ---------------------------
# class MahabharataChatbot:
#     def __init__(self):
#         self.gate = MahabharataGate()
#         self.retriever = ParagraphRetriever(MAHA_MASTER_EN)
#         self.rephraser = Rephraser()
#         self.tx = Translator()

#     def _not_allowed(self, target_lang: str) -> str:
#         return self.tx.translate(NOT_ALLOWED_MSG_EN, src_lang="en", tgt_lang=target_lang)

#     def _override(self, question: str) -> Optional[str]:
#         for pat, ans in FACT_OVERRIDES:
#             if pat.search(question or ""):
#                 return ans
#         return None

#     def ask(self, question: str, target_lang: str) -> Tuple[str, Optional[str]]:
#         if not question or not question.strip():
#             return self._not_allowed(target_lang), None
#         if not self.gate.is_mahabharata(question):
#             return self._not_allowed(target_lang), None

#         direct = self._override(question)
#         if direct:
#             answer_en = direct
#         else:
#             answer_en = self.retriever.retrieve(question, max_chars=900)
#             answer_en = self.rephraser.paraphrase(answer_en, question)

#         final = self.tx.translate(answer_en, src_lang=DEFAULT_SRC_LANG, tgt_lang=target_lang)
#         return final, "Mahabharata (in-memory)"

# # ---------------------------
# # CLI
# # ---------------------------
# def run_cli():
#     bot = MahabharataChatbot()

#     keys = list(LANG_OPTIONS.keys())
#     print("\nSelect answer language:")
#     for i, name in enumerate(keys, 1):
#         print(f"  {i}. {name}")

#     while True:
#         try:
#             choice = input(f"\nEnter choice number (default {keys.index(DEFAULT_LANG_NAME)+1}): ").strip()
#             if not choice:
#                 target_lang = LANG_OPTIONS[DEFAULT_LANG_NAME]
#                 break
#             num = int(choice)
#             if 1 <= num <= len(keys):
#                 target_lang = LANG_OPTIONS[keys[num - 1]]
#                 break
#         except Exception:
#             pass
#         print("Please enter a valid number from the list.")

#     print("\nAsk a Mahabharata question (blank to exit). Examples:")
#     print("  • Who was Karna and how did he die?")
#     print("  • What is the Bhagavad Gita about?")
#     print("  • Why did the Pandavas go to exile?")
#     print("  • Who are the main characters in Mahabharata?")
#     print("  • What happened in the Kurukshetra war?")
#     print("  • Tell me about Draupadi's swayamvara")
#     print("  • What is dharma according to Mahabharata?\n")

#     while True:
#         q = input("Your question: ").strip()
#         if not q:
#             print("Goodbye!")
#             break
#         ans, source = bot.ask(q, target_lang)
#         print("\n=== Answer ===")
#         print(ans)
#         if source:
#             print(f"\n[source: {source}]")
#         print("")

# # ---------------------------
# # API (prototype)
# # ---------------------------
# def run_api(host: str, port: int):
#     if not FASTAPI_AVAILABLE:
#         print("[!] FastAPI not available. Install: pip install fastapi uvicorn pydantic")
#         sys.exit(1)

#     bot = MahabharataChatbot()
#     app = FastAPI(title="Mahabharata Chatbot API", version="2.0.0", description="A comprehensive Mahabharata Q&A system with multilingual support")

#     app.add_middleware(
#         CORSMiddleware,
#         allow_origins=["*"],
#         allow_credentials=True,
#         allow_methods=["*"],
#         allow_headers=["*"],
#     )

#     @app.get("/languages")
#     def languages():
#         return [{"name": k, "code": v} for k, v in LANG_OPTIONS.items()]

#     @app.post("/ask", response_model=AskOut)
#     def ask(payload: AskIn):
#         lang = payload.target_lang if payload.target_lang in LANG_OPTIONS.values() else "en"
#         ans, src = bot.ask(payload.question, lang)
#         return AskOut(answer=ans, language=lang, source_title=src)

#     print(f"[i] API running at http://{host}:{port}  (POST /ask, GET /languages)")
#     uvicorn.run(app, host=host, port=port)

# # ---------------------------
# # Entrypoint
# # ---------------------------
# def main():
#     parser = argparse.ArgumentParser(description="Comprehensive Mahabharata Chatbot - Multilingual Q&A system focused exclusively on the Mahabharata epic and Hindu mythology. Features enhanced knowledge base, intelligent search, and API integration.")
#     parser.add_argument("--serve", action="store_true", help="Run as HTTP API instead of CLI")
#     parser.add_argument("--host", type=str, default="127.0.0.1", help="API host")
#     parser.add_argument("--port", type=int, default=8000, help="API port")
#     args = parser.parse_args()

#     if args.serve:
#         run_api(args.host, args.port)
#     else:
#         run_cli()

# if __name__ == "__main__":
#     main()







from __future__ import annotations
import sys, subprocess, re, argparse, os, time, json
from typing import Dict, Tuple, Optional, List
import requests
from urllib.parse import quote_plus

# ---------------------------
# Best-effort auto-installer (only if missing)
# ---------------------------
def ensure(pkg_import: str, pip_name: Optional[str] = None):
    try:
        return __import__(pkg_import)
    except Exception:
        pip_pkg = pip_name or pkg_import
        print(f"[i] Installing missing dependency: {pip_pkg} ...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", pip_pkg])
        return __import__(pkg_import)

def ensure_transformers():
    try:
        return __import__("transformers")
    except Exception:
        print("[i] Installing transformers ...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "transformers>=4.41"])
        return __import__("transformers")

def ensure_torch_cpu():
    try:
        return __import__("torch")
    except Exception:
        print("[i] Installing torch (CPU) ...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "torch"])
        return __import__("torch")

# Core deps (import, install only if missing)
torch = ensure_torch_cpu()
transformers = ensure_transformers()
_ = ensure("argostranslate", "argostranslate")
requests = ensure("requests", "requests")
beautifulsoup4 = ensure("bs4", "beautifulsoup4")

# Optional API deps (only when --serve used)
FASTAPI_AVAILABLE = True
try:
    fastapi = __import__("fastapi")
    uvicorn = ensure("uvicorn", "uvicorn")
    pydantic = ensure("pydantic", "pydantic")
    from fastapi import FastAPI
    from fastapi.middleware.cors import CORSMiddleware
    from pydantic import BaseModel
    from typing import Optional

    class AskIn(BaseModel):
        question: str
        target_lang: str = "en"
        detail_level: str = "short"  # Changed default to short
        expand: bool = False  # New field for expansion

    class AskOut(BaseModel):
        answer: str
        language: str
        source_title: Optional[str] = None
        sources: List[str] = []
        can_expand: bool = False  # New field to indicate if expansion is available

except Exception:
    FASTAPI_AVAILABLE = False

from transformers import pipeline
import argostranslate.package as argos_pkg
import argostranslate.translate as argos_trans
from bs4 import BeautifulSoup

# ---------------------------
# Config
# ---------------------------
DEFAULT_SRC_LANG = "en"
NOT_ALLOWED_MSG_EN = "I can only answer questions related to the Mahabharata epic and Hindu mythology. Please ask about characters, events, teachings, or stories from the Mahabharata."

LANG_OPTIONS: Dict[str, str] = {
    "English (en)": "en",
    "Hindi (hi)": "hi",
    "Tamil (ta)": "ta",
    "Telugu (te)": "te",
    "Bengali (bn)": "bn",
    "Marathi (mr)": "mr",
    "Kannada (kn)": "kn",
    "Gujarati (gu)": "gu",
    "Punjabi (pa)": "pa",
    "Malayalam (ml)": "ml",
    "Urdu (ur)": "ur",
    "French (fr)": "fr",
    "Spanish (es)": "es",
    "German (de)": "de",
    "Arabic (ar)": "ar",
    "Russian (ru)": "ru",
    "Japanese (ja)": "ja",
    "Chinese (zh)": "zh",
}
DEFAULT_LANG_NAME = "English (en)"

# Gemini API Configuration (hardcoded API key)
GEMINI_API_KEY = "AIzaSyCAhsQkjO17NDxmAeotFjAFE_iWsX4sYVg"
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash-latest:generateContent"

# ---------------------------
# Wikipedia Search Integration
# ---------------------------
class WikipediaSearcher:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'MahabharataChatbot/1.0 (Educational purposes)'
        })
        self.base_url = "https://en.wikipedia.org/api/rest_v1"
        self.search_url = "https://en.wikipedia.org/w/api.php"
    
    def search_wikipedia(self, query: str, max_results: int = 3) -> List[Dict]:
        """Search Wikipedia for Mahabharata-related content"""
        try:
            # Enhance query with Mahabharata context
            enhanced_query = f"{query} Mahabharata Hindu epic mythology"
            
            # Search for pages
            search_params = {
                'action': 'query',
                'format': 'json',
                'list': 'search',
                'srsearch': enhanced_query,
                'srlimit': max_results,
                'srprop': 'snippet|titlesnippet'
            }
            
            response = self.session.get(self.search_url, params=search_params, timeout=10)
            data = response.json()
            
            results = []
            if 'query' in data and 'search' in data['query']:
                for item in data['query']['search']:
                    page_title = item['title']
                    page_id = item['pageid']
                    snippet = re.sub(r'<[^>]+>', '', item.get('snippet', ''))
                    
                    # Get full page content
                    content = self.get_page_content(page_title)
                    
                    results.append({
                        'title': page_title,
                        'url': f"https://en.wikipedia.org/wiki/{page_title.replace(' ', '_')}",
                        'snippet': snippet,
                        'content': content[:2000] if content else snippet,
                        'source': 'Wikipedia'
                    })
            
            return results
            
        except Exception as e:
            print(f"[!] Wikipedia search failed: {e}")
            return []
    
    def get_page_content(self, page_title: str) -> str:
        """Get full content from Wikipedia page"""
        try:
            content_params = {
                'action': 'query',
                'format': 'json',
                'titles': page_title,
                'prop': 'extracts',
                'exintro': True,
                'explaintext': True,
                'exsectionformat': 'plain'
            }
            
            response = self.session.get(self.search_url, params=content_params, timeout=10)
            data = response.json()
            
            if 'query' in data and 'pages' in data['query']:
                for page_id, page_data in data['query']['pages'].items():
                    if 'extract' in page_data:
                        return page_data['extract']
            
            return ""
            
        except Exception as e:
            print(f"[!] Failed to get Wikipedia content for {page_title}: {e}")
            return ""

# ---------------------------
# Gemini AI Integration
# ---------------------------
class GeminiAI:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.available = bool(api_key)
    
    def generate_response(self, prompt: str, max_tokens: int = 500) -> str:
        """Generate response using Gemini AI"""
        if not self.available:
            return ""
        
        try:
            headers = {
                'Content-Type': 'application/json',
            }
            
            data = {
                "contents": [{
                    "parts": [{
                        "text": prompt
                    }]
                }],
                "generationConfig": {
                    "temperature": 0.7,
                    "topK": 40,
                    "topP": 0.95,
                    "maxOutputTokens": max_tokens,
                    "stopSequences": []
                },
                "safetySettings": [
                    {
                        "category": "HARM_CATEGORY_HARASSMENT",
                        "threshold": "BLOCK_MEDIUM_AND_ABOVE"
                    },
                    {
                        "category": "HARM_CATEGORY_HATE_SPEECH", 
                        "threshold": "BLOCK_MEDIUM_AND_ABOVE"
                    },
                    {
                        "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
                        "threshold": "BLOCK_MEDIUM_AND_ABOVE"
                    },
                    {
                        "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
                        "threshold": "BLOCK_MEDIUM_AND_ABOVE"
                    }
                ]
            }
            
            url = f"{GEMINI_API_URL}?key={self.api_key}"
            response = requests.post(url, headers=headers, json=data, timeout=30)
            
            if response.status_code == 200:
                result = response.json()
                if 'candidates' in result and result['candidates']:
                    candidate = result['candidates'][0]
                    if 'content' in candidate and 'parts' in candidate['content']:
                        content = candidate['content']['parts'][0]['text']
                        return content.strip()
            else:
                print(f"[!] Gemini API error: {response.status_code} - {response.text}")
                
        except Exception as e:
            print(f"[!] Gemini API failed: {e}")
        
        return ""
    
    def analyze_question_type(self, question: str) -> str:
        """Analyze what type of answer format is needed"""
        question_lower = question.lower()
        
        # Check for list/points questions
        if any(keyword in question_lower for keyword in [
            'list', 'name all', 'all the', 'types', 'kinds', 'categories', 
            'main', 'important', 'key', 'teachings', 'lessons', 'principles',
            'characteristics', 'qualities', 'features', 'aspects'
        ]):
            return "points"
        # Check for short answer questions
        elif any(keyword in question_lower for keyword in [
            'who is', 'what is', 'when', 'where', 'how many', 'which'
        ]):
            return "short"
        # Default to paragraph format
        else:
            return "paragraph"

# ---------------------------
# Enhanced Gate (Mahabharata-only)
# ---------------------------
class MahabharataGate:
    def __init__(self):
        # Enhanced keyword matching
        self.kw = re.compile(
            r"\b(mahabharata|mahabaratha|mahabharat|pandava|pandavas|kaurava|kauravas|kurukshetra|bhishma|drona|karna|"
            r"krishna|arjuna|yudhishthira|yudhishthir|bhima|bhim|nakula|sahadeva|draupadi|duryodhana|ashvatthama|"
            r"vyasa|indraprastha|hastinapura|gita|bhagavad\s*gita|dharma|karma|exile|dice\s*game|"
            r"swayamvara|bakasura|vidura|shakuni|kunti|gandhari|dhritarashtra|pandu|"
            r"janamejaya|vaishampayana|sauti|naimisha|bharata|kuru|hastinapura|"
            r"ekachakra|lacquer\s*house|lakshagriha|shikhandi|dhrishtadyumna|"
            r"epic|mythology|hindu|vedas|sanskrit|ancient\s*india|indian\s*epic|"
            r"abhimanyu|ghatotkacha|barbarik|hidimba|subhadra|uttara|parikshit|"
            r"dronacharya|kripacharya|shalya|jayadratha|dushasana|bharat\s*varsh|"
            r"kshatriya|brahmin|varna|ashram|yuga|kaliyuga|dwaparyuga|"
            r"five\s+pandava|5\s+pandava|pandava\s+brother|five\s+brother)\b",
            re.I
        )
        
        # Common phrases that should be recognized
        self.phrases = [
            r"name\s+all\s+the\s+\d+\s+pandava",
            r"who\s+are\s+the\s+pandava",
            r"list\s+the\s+pandava",
            r"five\s+pandava",
            r"5\s+pandava",
            r"pandava\s+brother",
            r"main\s+teaching",
            r"lesson.*mahabharata",
            r"teaching.*mahabharata"
        ]
    
    def is_mahabharata(self, question: str) -> bool:
        if not question:
            return False
            
        # Check main keywords
        if self.kw.search(question):
            return True
            
        # Check specific phrases
        question_lower = question.lower()
        for phrase_pattern in self.phrases:
            if re.search(phrase_pattern, question_lower):
                return True
        
        # Check for common character names that might not have explicit context
        common_names = re.compile(
            r"\b(arjuna|krishna|karna|bhima|yudhishthira|draupadi|duryodhana|bhishma|drona)\b",
            re.I
        )
        return bool(common_names.search(question))

# ---------------------------
# Enhanced Answer Generator
# ---------------------------
class AnswerGenerator:
    def __init__(self):
        self.wiki_searcher = WikipediaSearcher()
        self.gemini = GeminiAI(GEMINI_API_KEY)
    
    def generate_answer(self, question: str, detail_level: str = "short", expand: bool = False) -> Tuple[str, List[str], bool]:
        """Generate comprehensive answer using Wikipedia and Gemini AI"""
        
        print(f"[i] Searching Wikipedia for: {question}")
        
        # Search Wikipedia first
        wiki_results = self.wiki_searcher.search_wikipedia(question, max_results=3)
        
        if not wiki_results:
            print("[!] No Wikipedia results found")
            return self._direct_gemini_response(question, detail_level, expand), [], True
        
        # Combine Wikipedia content
        combined_content = ""
        sources = []
        
        for result in wiki_results:
            combined_content += f"Source: {result['title']}\n{result['content']}\n\n"
            sources.append(result['url'])
        
        print(f"[i] Found {len(wiki_results)} Wikipedia sources")
        
        # Use Gemini AI to process the information
        if self.gemini.available:
            prompt = self._create_gemini_prompt(question, combined_content, detail_level, expand)
            print("[i] Processing with Gemini AI...")
            
            ai_response = self.gemini.generate_response(prompt, self._get_max_tokens(detail_level, expand))
            
            if ai_response:
                return ai_response, sources, True
            else:
                print("[!] Gemini AI failed, falling back to direct response")
        
        # Fallback if Gemini fails
        return self._process_wikipedia_content(question, combined_content, detail_level, expand), sources, True
    
    def _direct_gemini_response(self, question: str, detail_level: str, expand: bool) -> str:
        """Get direct response from Gemini when no search results"""
        if not self.gemini.available:
            return "I apologize, but I couldn't find information about your question. Please ensure you're asking about the Mahabharata epic."
        
        prompt = f"""You are an expert on the Mahabharata epic and Hindu mythology. Answer this question about the Mahabharata:

Question: {question}

Instructions:
- Focus specifically on the Mahabharata epic
- {self._get_detail_instruction(detail_level, expand)}
- {self._get_format_instruction(question, expand)}
- If this is not related to Mahabharata, politely redirect to Mahabharata topics
- Be accurate and informative
- Use your knowledge of the epic to provide a comprehensive answer
- {self._get_followup_instruction(expand)}

Answer:"""
        
        return self.gemini.generate_response(prompt, self._get_max_tokens(detail_level, expand)) or \
               "I apologize, but I couldn't generate a response. Please try rephrasing your question about the Mahabharata."
    
    def _create_gemini_prompt(self, question: str, content: str, detail_level: str, expand: bool) -> str:
        """Create optimized prompt for Gemini"""
        
        return f"""You are an expert scholar of the Mahabharata epic and Hindu mythology. Using the provided source material, answer the following question accurately and comprehensively.

Question: {question}

Source Material:
{content}

Instructions:
- Answer based primarily on the provided sources
- {self._get_detail_instruction(detail_level, expand)}
- {self._get_format_instruction(question, expand)}
- Focus specifically on Mahabharata content
- Be factually accurate and engaging
- Include relevant context and background when helpful
- If the sources don't fully answer the question, use your knowledge of the Mahabharata to supplement
- {self._get_followup_instruction(expand)}
- Always complete the answer to the question.
- In the just suggest user a few more related interesting topics to learn about.
- Stop every answer with a full stop.
- Decide the length of the answer based on the instructions in the question.

Provide a clear, informative answer:"""
    
    def _get_detail_instruction(self, detail_level: str, expand: bool) -> str:
        """Get instruction based on detail level and expansion"""
        if expand:
            return "Provide a comprehensive, detailed answer with full context, examples, and background information"
        
        instructions = {
            "short": "Provide a concise answer in 1-2 sentences",
            "medium": "Provide a brief answer in 2-3 sentences", 
            "long": "Provide a detailed answer in 1 paragraph"
        }
        return instructions.get(detail_level, instructions["short"])
    
    def _get_format_instruction(self, question: str, expand: bool) -> str:
        """Get formatting instruction based on question type"""
        format_type = self.gemini.analyze_question_type(question)
        
        if expand:
            if format_type == "points":
                return "Format as detailed numbered points with explanations for each point"
            else:
                return "Provide a well-structured detailed response with multiple paragraphs"
        else:
            if format_type == "points":
                return "Format as a simple numbered list (maximum 5-6 points, each point should be brief)"
            elif format_type == "short":
                return "Provide a direct, concise answer"
            else:
                return "Provide a brief paragraph response"
    
    def _get_followup_instruction(self, expand: bool) -> str:
        """Get follow-up instruction"""
        if not expand:
            return "End with: 'Would you like to learn more? (Type yes for detailed information)'"
        else:
            return ""
    
    def _get_max_tokens(self, detail_level: str, expand: bool) -> int:
        """Get max tokens based on detail level and expansion"""
        if expand:
            return 800
        
        tokens = {
            "short": 100,
            "medium": 150,
            "long": 250
        }
        return tokens.get(detail_level, 100)
    
    def _process_wikipedia_content(self, question: str, content: str, detail_level: str, expand: bool) -> str:
        """Process Wikipedia content locally if Gemini fails"""
        if not content.strip():
            return "I apologize, but I couldn't find specific information about your question in available sources."
        
        # Extract most relevant sentences
        sentences = re.split(r'(?<=[\.\!\?])\s+', content)
        keywords = re.findall(r"\b\w+\b", question.lower())
        
        # Score sentences by relevance
        scored_sentences = []
        for sentence in sentences:
            if len(sentence.strip()) < 20:  # Skip very short sentences
                continue
                
            score = 0
            sentence_lower = sentence.lower()
            
            # Score based on keyword matches
            for keyword in keywords:
                if keyword in sentence_lower:
                    score += 1
                    # Bonus for exact matches
                    if re.search(r'\b' + re.escape(keyword) + r'\b', sentence_lower):
                        score += 2
            
            # Bonus for Mahabharata-specific terms
            mahabharata_terms = ['mahabharata', 'pandava', 'kaurava', 'krishna', 'arjuna', 'kurukshetra']
            for term in mahabharata_terms:
                if term in sentence_lower:
                    score += 1
            
            if score > 0:
                scored_sentences.append((score, sentence))
        
        # Sort by relevance
        scored_sentences.sort(key=lambda x: x[0], reverse=True)
        
        # Select sentences based on detail level
        if expand:
            num_sentences = 8
        else:
            num_sentences = {
                "short": 1,
                "medium": 2, 
                "long": 3
            }.get(detail_level, 1)
        
        selected = [sent for _, sent in scored_sentences[:num_sentences]]
        
        if not selected:
            return "I found some information but couldn't extract content specific to your question. Please try rephrasing your question about the Mahabharata."
        
        result = " ".join(selected)
        
        if not expand:
            result += "\n\nWould you like to learn more? (Type yes for detailed information)"
        
        return result

# ---------------------------
# Translator (Argos Translate, EN->XX only)
# ---------------------------
class Translator:
    def __init__(self):
        self.cache_installed = set()
        try:
            argos_pkg.update_package_index()
        except Exception:
            pass
    
    def _ensure_pair(self, src: str, tgt: str) -> bool:
        if src == tgt:
            return True
        key = f"{src}->{tgt}"
        if key in self.cache_installed:
            return True
        try:
            available = argos_pkg.get_available_packages()
            matches = [p for p in available if p.from_code == src and p.to_code == tgt]
            if not matches:
                installed = argos_pkg.get_installed_packages()
                ok = any(p.from_code == src and p.to_code == tgt for p in installed)
                if ok: 
                    self.cache_installed.add(key)
                return ok
            pkg = matches[0]  # Take first match
            pkg.install()
            self.cache_installed.add(key)
            return True
        except Exception:
            try:
                installed = argos_pkg.get_installed_packages()
                ok = any(p.from_code == src and p.to_code == tgt for p in installed)
                if ok: 
                    self.cache_installed.add(key)
                return ok
            except Exception:
                return False
    
    def translate(self, text: str, src_lang: str, tgt_lang: str) -> str:
        if not text.strip():
            return ""
        if tgt_lang == src_lang or tgt_lang == "en":
            return text
        if src_lang != "en":
            src_lang = "en"
        if not self._ensure_pair(src_lang, tgt_lang):
            return text
        try:
            return argos_trans.translate(text, src_lang, tgt_lang)
        except Exception:
            return text

# ---------------------------
# Main Orchestrator
# ---------------------------
class MahabharataChatbot:
    def __init__(self):
        self.gate = MahabharataGate()
        self.answer_gen = AnswerGenerator()
        self.tx = Translator()
        
        # Display setup info
        print("[i] Enhanced Mahabharata Chatbot initialized")
        print("[i] Wikipedia Search: Available")
        if GEMINI_API_KEY:
            print("[i] Gemini AI: Available")
        else:
            print("[i] Gemini AI: Not available")

    def _not_allowed(self, target_lang: str) -> str:
        return self.tx.translate(NOT_ALLOWED_MSG_EN, src_lang="en", tgt_lang=target_lang)

    def ask(self, question: str, target_lang: str, detail_level: str = "short", expand: bool = False) -> Tuple[str, Optional[str], List[str], bool]:
        if not question or not question.strip():
            return self._not_allowed(target_lang), None, [], False
        
        # Check for expansion request
        if question.lower().strip() in ['yes', 'y', 'yeah', 'expand', 'more']:
            # For expansion requests, we need the original question
            # Since this is designed for CLI interaction, we'll treat this as an expansion
            # but we need a fallback question about Bhagavad Gita
            question = "What is the Bhagavad Gita?"
            expand = True
        
        if not self.gate.is_mahabharata(question):
            return self._not_allowed(target_lang), None, [], False

        # Generate answer
        print(f"[i] Processing question: {question}")
        answer_en, sources, can_expand = self.answer_gen.generate_answer(question, detail_level, expand)
        
        # Translate if needed
        if target_lang != "en":
            print(f"[i] Translating to {target_lang}")
            final_answer = self.tx.translate(answer_en, src_lang=DEFAULT_SRC_LANG, tgt_lang=target_lang)
        else:
            final_answer = answer_en
        
        source_title = f"Wikipedia + AI ({len(sources)} sources)" if sources else "AI Knowledge"
        
        return final_answer, source_title, sources, can_expand
# ---------------------------
# Enhanced CLI Interface
# ---------------------------
def run_cli():
    bot = MahabharataChatbot()

    keys = list(LANG_OPTIONS.keys())
    print("\nSelect answer language:")
    for i, name in enumerate(keys, 1):
        print(f"  {i}. {name}")

    while True:
        try:
            choice = input(f"\nEnter choice number (default {keys.index(DEFAULT_LANG_NAME)+1}): ").strip()
            if not choice:
                target_lang = LANG_OPTIONS[DEFAULT_LANG_NAME]
                break
            num = int(choice)
            if 1 <= num <= len(keys):
                target_lang = LANG_OPTIONS[keys[num - 1]]
                break
        except Exception:
            pass
        print("Please enter a valid number from the list.")

    print(f"\nAsk a Mahabharata question (blank to exit). Examples:")
    print("  • Who is Arjuna?")
    print("  • What is the Bhagavad Gita about?")
    print("  • Name all the 5 pandavas")
    print("  • Tell me the main teachings of Mahabharata")
    print("  • Why did the Pandavas go to exile?")
    print("  • Tell me about the Kurukshetra war")
    print("  • What lessons does Mahabharata teach about dharma?")
    print("  • List the main characters of Mahabharata")
    print("  • What happened during Draupadi's vastraharan?")
    print("  • Explain the concept of karma in Mahabharata\n")

    last_question = ""
    
    while True:
        q = input("Your question: ").strip()
        if not q:
            print("Goodbye!")
            break
        
        # Check if user wants to expand on last answer
        expand = False
        if q.lower() in ['yes', 'y', 'yeah', 'expand', 'more'] and last_question:
            q = last_question
            expand = True
            print(f"\n[Expanding on: {last_question}]")
        else:
            last_question = q
        
        print("\n[Searching Wikipedia and processing with AI...]")
        ans, source, sources, can_expand = bot.ask(q, target_lang, "short", expand)
        
        print("\n" + "="*60)
        print("ANSWER")
        print("="*60)
        print(ans)
        
        if source:
            print(f"\n[Source: {source}]")
        
        if sources:
            print("\nWikipedia sources consulted:")
            for i, src in enumerate(sources[:3], 1):
                print(f"  {i}. {src}")
        
        print("")

# ---------------------------
# Enhanced API Interface
# ---------------------------
def run_api(host: str, port: int):
    if not FASTAPI_AVAILABLE:
        print("[!] FastAPI not available. Install: pip install fastapi uvicorn pydantic")
        sys.exit(1)

    bot = MahabharataChatbot()
    app = FastAPI(
        title="Enhanced Mahabharata Chatbot API", 
        version="3.1.0", 
        description="Comprehensive Mahabharata Q&A system with Wikipedia search, Gemini AI integration, expandable answers, and multilingual support"
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/")
    def root():
        return {
            "message": "Enhanced Mahabharata Chatbot API",
            "version": "3.1.0",
            "endpoints": ["/ask", "/languages", "/health"],
            "features": ["Wikipedia Search", "Gemini AI Integration", "Expandable Answers", "Multilingual", "Smart Recognition"]
        }

    @app.get("/languages")
    def languages():
        return [{"name": k, "code": v} for k, v in LANG_OPTIONS.items()]

    @app.get("/health")
    def health():
        return {
            "status": "healthy",
            "gemini_ai": bool(GEMINI_API_KEY),
            "wikipedia_search": True,
            "translation": True
        }

    @app.post("/ask", response_model=AskOut)
    def ask(payload: AskIn):
        lang = payload.target_lang if payload.target_lang in LANG_OPTIONS.values() else "en"
        detail = payload.detail_level if payload.detail_level in ["short", "medium", "long"] else "short"
        
        ans, src, sources, can_expand = bot.ask(payload.question, lang, detail, payload.expand)
        
        return AskOut(
            answer=ans, 
            language=lang, 
            source_title=src,
            sources=sources,
            can_expand=can_expand and not payload.expand
        )

    print(f"[i] Enhanced API running at http://{host}:{port}")
    print(f"[i] Documentation at http://{host}:{port}/docs")
    uvicorn.run(app, host=host, port=port)

# ---------------------------
# Main Entry Point
# ---------------------------
def main():
    parser = argparse.ArgumentParser(
        description="Enhanced Mahabharata Chatbot - AI-powered Q&A system with Wikipedia search and Gemini AI, "
                   "focused exclusively on the Mahabharata epic and Hindu mythology. "
                   "Features real-time Wikipedia search, Gemini AI processing, expandable answers, "
                   "improved question recognition, and comprehensive multilingual support."
    )
    parser.add_argument("--serve", action="store_true", help="Run as HTTP API instead of CLI")
    parser.add_argument("--host", type=str, default="127.0.0.1", help="API host (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8000, help="API port (default: 8000)")
    args = parser.parse_args()

    # Display startup info
    print("\n" + "="*70)
    print("ENHANCED MAHABHARATA CHATBOT")
    print("="*70)
    print("Features:")
    print("• Wikipedia search integration")
    print("• Gemini AI-powered response generation")
    print("• Smart answer formatting (points/paragraphs)")
    print("• Expandable answers (short initial + detailed on request)")
    print("• Improved question recognition (including 'Name all 5 pandavas')")
    print("• Multilingual support (19+ languages)")
    print("• Mahabharata-specific content filtering")
    print("• Interactive follow-up system")
    print("="*70)
    
    if args.serve:
        run_api(args.host, args.port)
    else:
        run_cli()

if __name__ == "__main__":
    main()