# -*- coding: utf-8 -*-
"""우아호흡 정적 사이트 생성기 — 화면 안내 호흡 타이머(자체 제작 애니메이션·소리 합성, 외부 자료 없음).
출력: _site/ (홈 타이머, 호흡법 6개 상세, 목적별 5개, 안내, sitemap). 호흡 안내는 일반적인 이완·휴식 참고용이며 의학적 조언이 아니다.
"""
import json, shutil, sys
from datetime import datetime, timedelta, timezone

from common import *  # noqa

sys.stdout.reconfigure(encoding="utf-8")
TODAY = (datetime.now(timezone.utc) + timedelta(hours=9)).date()

IN, HOLD, OUT_ = "in", "hold", "out"
TECH = [
    dict(slug="diaphragm", name="복식호흡 (4-6 호흡)", short="복식호흡", pat="들숨 4초 · 날숨 6초", phases=[["들이쉬기", 4, IN], ["내쉬기", 6, OUT_]],
         summary="배가 부풀었다 가라앉는 것을 느끼며 천천히 쉬는 가장 기본적인 호흡입니다. 날숨을 들숨보다 길게 해 몸의 긴장을 풀어 주는 데 많이 쓰입니다.",
         steps=["편하게 앉거나 누워 한 손을 배 위에 올립니다.", "코로 4초 동안 숨을 들이쉬며 배가 부풀도록 합니다(어깨는 올리지 않습니다).", "입술을 살짝 오므리고 6초 동안 천천히 내쉬며 배가 들어가는 것을 느낍니다.", "이 과정을 3~5분 반복합니다."],
         when=["하루 중 잠깐 긴장을 풀고 싶을 때", "호흡 연습을 처음 시작할 때", "자기 전 몸을 가라앉히고 싶을 때"],
         caution="어지럽거나 손발이 저리면 속도를 늦추거나 평소처럼 숨을 쉬세요. 숨을 억지로 크게 쉬지 않아도 됩니다.",
         faq=[("복식호흡은 왜 날숨을 길게 하나요?", "날숨을 길게 하면 몸이 이완 쪽으로 가기 쉽다고 알려져 있어 휴식용 호흡에 많이 씁니다. 개인차가 있습니다."), ("얼마나 해야 하나요?", "처음에는 하루 1~3분으로 시작해 편해지면 5분 정도로 늘리는 것을 많이 권합니다.")]),
    dict(slug="478", name="4-7-8 호흡", short="4-7-8 호흡", pat="들숨 4초 · 멈춤 7초 · 날숨 8초", phases=[["들이쉬기", 4, IN], ["멈추기", 7, HOLD], ["내쉬기", 8, OUT_]],
         summary="들숨 4초, 숨 멈춤 7초, 날숨 8초로 쉬는 호흡입니다. 잠들기 전 몸을 가라앉히는 용도로 널리 소개됩니다.",
         steps=["편한 자세로 앉아 혀끝을 윗니 뒤 잇몸에 가볍게 댑니다.", "코로 4초 동안 조용히 들이쉽니다.", "7초 동안 숨을 멈춥니다(힘들면 3~4초로 줄입니다).", "입으로 8초 동안 길게 내쉽니다.", "처음에는 4번 정도만 반복합니다."],
         when=["잠자리에 누워 마음이 가라앉지 않을 때", "긴장이 올라온 순간 잠깐 멈추고 싶을 때"],
         caution="숨을 멈추는 구간이 있어 어지러울 수 있습니다. 처음에는 횟수를 적게 하고, 힘들면 멈춤을 줄이세요. 심장·호흡기 질환이 있거나 임신 중이면 시작 전에 의사와 상담하세요.",
         faq=[("처음부터 7초를 멈춰야 하나요?", "아닙니다. 편한 만큼만 멈추고 비율(4:7:8)만 유지해도 됩니다. 힘들면 2-3-4처럼 절반으로 줄여 시작하세요."), ("낮에 해도 되나요?", "낮에도 할 수 있지만 졸릴 수 있어 운전이나 집중이 필요한 작업 직전에는 피하는 편이 좋습니다.")]),
    dict(slug="box", name="박스 호흡 (4-4-4-4)", short="박스 호흡", pat="들숨 4초 · 멈춤 4초 · 날숨 4초 · 멈춤 4초", phases=[["들이쉬기", 4, IN], ["멈추기", 4, HOLD], ["내쉬기", 4, OUT_], ["멈추기", 4, HOLD]],
         summary="네 구간을 같은 길이로 쉬는 호흡입니다. 정사각형의 네 변을 따라가듯 일정하게 쉬어 집중을 가다듬을 때 쓰입니다.",
         steps=["허리를 펴고 앉아 어깨 힘을 뺍니다.", "코로 4초 들이쉽니다.", "4초 숨을 멈춥니다.", "코나 입으로 4초 내쉽니다.", "다시 4초 멈추고 반복합니다."],
         when=["일을 시작하기 전 집중하고 싶을 때", "발표·면접 전 긴장을 정리하고 싶을 때", "짧게 1~2분 쉬어 가고 싶을 때"],
         caution="멈춤 구간이 부담되면 3초로 줄이세요. 어지럽거나 답답하면 평소 호흡으로 돌아옵니다.",
         faq=[("박스 호흡은 몇 분 하면 되나요?", "1~3분만 해도 리듬을 느끼기에 충분합니다. 시간이 넉넉하면 5분까지 늘려 보세요."), ("꼭 4초여야 하나요?", "아니요. 3초나 5초처럼 편한 길이를 정해 네 구간을 같게 하면 됩니다.")]),
    dict(slug="coherent", name="공명 호흡 (5-5 호흡)", short="공명 호흡", pat="들숨 5초 · 날숨 5초", phases=[["들이쉬기", 5, IN], ["내쉬기", 5, OUT_]],
         summary="들숨과 날숨을 같은 길이로 부드럽게 이어 가는 호흡입니다. 분당 약 6번의 느리고 규칙적인 리듬이라 편안한 이완 연습으로 많이 쓰입니다.",
         steps=["의자에 기대 앉아 눈을 가볍게 감거나 한 곳을 편하게 봅니다.", "코로 5초 동안 부드럽게 들이쉽니다.", "멈추지 말고 바로 5초 동안 내쉽니다.", "물결처럼 끊김 없이 5~10분 이어 갑니다."],
         when=["마음이 분주해서 천천히 정리하고 싶을 때", "명상 전 몸을 가라앉힐 때", "길게(5~10분) 규칙적으로 쉬고 싶을 때"],
         caution="숨을 크게 쉬려고 힘주지 마세요. 어지러우면 길이를 줄여 4-4로 바꿔도 됩니다.",
         faq=[("5초가 길게 느껴지면요?", "4초나 3초로 줄여도 됩니다. 중요한 것은 들숨과 날숨이 비슷하고 편안한 것입니다."), ("눈을 감아야 하나요?", "편한 쪽을 고르세요. 졸리면 눈을 뜨고, 집중이 안 되면 감아도 됩니다.")]),
    dict(slug="sigh", name="한숨 호흡 (생리적 한숨)", short="한숨 호흡", pat="들숨 3초 + 짧은 들숨 1초 · 날숨 6초", phases=[["들이쉬기", 3, IN], ["한 번 더 짧게", 1, IN], ["길게 내쉬기", 6, OUT_]],
         summary="코로 숨을 두 번 나눠 들이쉬고 입으로 길게 내쉬는 호흡입니다. 한숨을 쉬듯 한 번에 긴장을 풀고 싶을 때 짧게 씁니다.",
         steps=["편하게 서거나 앉아 어깨 힘을 뺍니다.", "코로 3초 동안 들이쉽니다.", "숨이 가득 찬 상태에서 코로 한 번 더 짧게 들이쉽니다.", "입으로 6초 동안 한숨 쉬듯 천천히 내쉽니다.", "2~5번만 해도 충분합니다."],
         when=["갑자기 긴장되거나 답답할 때", "화나는 일이 있었을 때 잠깐 숨 고르기", "컴퓨터 앞에서 1분 쉬어 갈 때"],
         caution="짧게(몇 번) 하는 호흡입니다. 오래 반복하면 어지러울 수 있으니 2~5번에서 멈추세요.",
         faq=[("몇 번 하면 되나요?", "2~5번이면 충분합니다. 효과를 보려고 오래 반복하지 마세요."), ("들숨을 두 번 하는 이유가 있나요?", "한 번에 채우지 못한 폐를 한 번 더 채우고 길게 내쉬는 방식으로 알려져 있습니다. 느낌에는 개인차가 있습니다.")]),
    dict(slug="pursed", name="입술 오므리기 호흡 (2-4 호흡)", short="입술 오므리기 호흡", pat="들숨 2초 · 날숨 4초", phases=[["코로 들이쉬기", 2, IN], ["입술 오므리고 내쉬기", 4, OUT_]],
         summary="입술을 오므려 촛불을 끄듯 천천히 내쉬는 호흡입니다. 숨이 가쁠 때 호흡 속도를 늦추는 데 쓰이는 간단한 방법입니다.",
         steps=["편하게 앉아 어깨 힘을 뺍니다.", "코로 2초 동안 들이쉽니다.", "입술을 오므려 촛불을 부드럽게 끄듯 4초 동안 내쉽니다.", "숨이 편안해질 때까지 반복합니다."],
         when=["계단을 오른 뒤 숨이 찰 때", "숨이 가쁘고 마음이 급할 때 속도를 늦추고 싶을 때"],
         caution="숨이 가쁜 증상이 자주 있거나 가슴 통증이 있다면 이 방법으로 해결하려 하지 말고 의료진과 상담하세요.",
         faq=[("촛불 끄듯이란 어느 정도인가요?", "입김이 약하게 나가 촛불이 살짝 흔들릴 정도의 세기입니다. 세게 불지 않습니다."), ("누워서 해도 되나요?", "네, 누워서도 할 수 있습니다. 편한 자세를 고르세요.")]),
]
TBY = {t["slug"]: t for t in TECH}
PURPOSE = [
    dict(slug="sleep", name="잠들기 전", slugs=["478", "diaphragm", "coherent"], lead="잠자리에서 생각이 많을 때 천천히 호흡을 가라앉히는 순서입니다.", tip="불을 낮추고 화면 밝기를 줄인 뒤 누운 자세에서 시작하세요. 4-7-8 호흡은 4번만 해 보고, 어지러우면 복식호흡으로 바꾸세요."),
    dict(slug="anxiety", name="긴장·불안할 때", slugs=["sigh", "coherent", "diaphragm"], lead="갑자기 긴장되거나 마음이 급할 때 몸의 속도를 먼저 늦추는 순서입니다.", tip="한숨 호흡 2~3번으로 먼저 힘을 뺀 뒤 공명 호흡으로 3~5분 이어 가세요. 증상이 심하거나 계속되면 전문가와 상담하세요."),
    dict(slug="focus", name="집중이 필요할 때", slugs=["box", "coherent", "diaphragm"], lead="일이나 공부를 시작하기 전 리듬을 정리하는 순서입니다.", tip="박스 호흡을 1~2분 한 뒤 바로 일을 시작하세요. 오래 하면 졸릴 수 있습니다."),
    dict(slug="anger", name="화가 날 때", slugs=["sigh", "pursed", "diaphragm"], lead="감정이 올라온 순간 바로 말하거나 행동하지 않고 숨부터 고르는 순서입니다.", tip="한숨 호흡 2~3번 뒤 입술 오므리기 호흡으로 천천히 내쉬세요. 자리를 잠깐 벗어나 물을 마시는 것도 도움이 됩니다."),
    dict(slug="break", name="1분 쉬어 갈 때", slugs=["box", "sigh", "pursed"], lead="자리에서 1분 안에 끝나는 짧은 호흡입니다.", tip="타이머를 1분으로 맞추고 의자에 기대 앉아 시작하세요. 책상 앞에서 가장 부담 없는 방법은 한숨 호흡입니다."),
]


def phases_json(t):
    return json.dumps(t["phases"], ensure_ascii=False, separators=(",", ":"))


def timer(t, minutes=3):
    return ('<div class="breath-box" id="breath" data-phases=\'%s\' data-name="%s">'
            '<div class="breath-stage"><div class="breath-circle" id="b-circle"></div><div class="breath-text"><b id="b-label">시작을 누르세요</b><span id="b-count"></span></div></div>'
            '<div class="breath-ctl"><label>시간 <select id="b-min"><option value="1">1분</option><option value="3" selected>3분</option><option value="5">5분</option><option value="10">10분</option></select></label>'
            '<label><input type="checkbox" id="b-sound"> 부드러운 소리</label>'
            '<button type="button" id="b-start" class="btn">시작</button></div>'
            '<p class="breath-meta"><span id="b-cycles">0회</span> · 남은 시간 <span id="b-left">-</span> · 오늘 연습 <span id="b-today">0분</span></p></div>' % (phases_json(t), esc(t["short"])))


def tlink(t):
    return '<a class="card" href="/technique/%s/"><b>%s</b><span>%s</span></a>' % (t["slug"], esc(t["short"]), esc(t["pat"]))


def page_technique(t):
    path = "/technique/%s/" % t["slug"]
    others = [o for o in TECH if o is not t]
    body = ['<div class="page-head"><h1>%s</h1><p>%s</p></div>' % (esc(t["name"]), esc(t["pat"])), '<p class="lead">%s</p>' % esc(t["summary"]), timer(t), ad(),
            '<h2 class="group-title">하는 방법</h2><ol class="lead">%s</ol>' % "".join("<li>%s</li>" % esc(s) for s in t["steps"]),
            '<h2 class="group-title">이럴 때 해 보세요</h2><ul class="lead">%s</ul>' % "".join("<li>%s</li>" % esc(w) for w in t["when"]),
            '<div class="note-box"><b>주의</b> — %s 이 호흡 안내는 일반적인 휴식 참고용이며 의학적 치료를 대신하지 않습니다.</div>' % esc(t["caution"]),
            '<h2 class="group-title">다른 호흡법</h2><div class="card-grid">%s</div>' % "".join(tlink(o) for o in others[:4]),
            '<script src="/assets/js/breath.js"></script>']
    write(path, layout(path, "%s 타이머 - 하는 방법과 주의점" % t["name"], "%s(%s) 화면 타이머와 하는 방법, 주의점을 정리했습니다. 1·3·5·10분 연습과 부드러운 소리 안내." % (t["name"], t["pat"]), "\n".join(body), t["faq"],
                       [("홈", "/"), ("호흡법", "/technique/"), (t["short"], path)], coupang=False), "0.8")


def page_purpose(p):
    path = "/purpose/%s/" % p["slug"]
    ts = [TBY[s] for s in p["slugs"]]
    body = ['<div class="page-head"><h1>%s 호흡법</h1><p>%s</p></div>' % (esc(p["name"]), esc(p["lead"])), timer(ts[0], 3), ad(),
            '<h2 class="group-title">추천 순서</h2><ol class="lead">%s</ol>' % "".join('<li><a href="/technique/%s/"><b>%s</b></a> — %s. %s</li>' % (t["slug"], esc(t["short"]), esc(t["pat"]), esc(t["summary"].split(".")[0] + ".")) for t in ts),
            '<h2 class="group-title">팁</h2><p class="lead">%s</p>' % esc(p["tip"]),
            '<div class="note-box">호흡 안내는 휴식 참고용이며 의학적 조언이 아닙니다. 어지럽거나 불편하면 즉시 멈추고, 증상이 계속되면 전문가와 상담하세요.</div>',
            '<h2 class="group-title">다른 목적</h2><div class="chips">%s</div>' % "".join('<a class="chip" href="/purpose/%s/">%s</a>' % (o["slug"], esc(o["name"])) for o in PURPOSE if o is not p),
            '<script src="/assets/js/breath.js"></script>']
    faq = [("%s에는 어떤 호흡이 좋나요?" % p["name"], "이 페이지에서는 %s 순서를 소개합니다. 맞는 방법은 사람마다 다르니 편한 것을 고르세요." % ", ".join(t["short"] for t in ts)),
           ("얼마나 해야 하나요?", "처음에는 1~3분으로 시작하세요. 편안하면 5분까지 늘릴 수 있습니다.")]
    write(path, layout(path, "%s 호흡법 - 타이머와 추천 순서" % p["name"], "%s 호흡법 %d가지와 화면 타이머. %s" % (p["name"], len(ts), p["lead"]), "\n".join(body), faq, [("홈", "/"), ("목적별", "/purpose/"), (p["name"], path)]), "0.8")


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    for ch in OUT.iterdir():
        shutil.rmtree(ch) if ch.is_dir() else ch.unlink()
    for t in TECH:
        page_technique(t)
    for p in PURPOSE:
        page_purpose(p)
    write("/technique/", layout("/technique/", "호흡법 6가지 비교", "복식호흡·4-7-8·박스 호흡·공명 호흡·한숨 호흡·입술 오므리기 호흡을 비교하고 타이머로 연습하세요.",
                                '<div class="page-head"><h1>호흡법 6가지</h1></div>' + ad() + '<div class="card-grid">%s</div>' % "".join(tlink(t) for t in TECH), None, [("홈", "/"), ("호흡법", "/technique/")]), "0.8")
    write("/purpose/", layout("/purpose/", "목적별 호흡법", "잠들기 전·긴장될 때·집중·화날 때·1분 휴식 목적별로 호흡법을 고르세요.",
                              '<div class="page-head"><h1>목적별 호흡법</h1></div>' + ad() + '<div class="card-grid">%s</div>' % "".join('<a class="card" href="/purpose/%s/"><b>%s</b><span>%s</span></a>' % (p["slug"], esc(p["name"]), esc(" → ".join(TBY[s]["short"] for s in p["slugs"]))) for p in PURPOSE), None, [("홈", "/"), ("목적별", "/purpose/")]), "0.8")
    t0 = TBY["diaphragm"]
    body = ['<div class="hero"><h1>화면을 따라 숨 쉬는 호흡 타이머</h1><p>원이 커지면 들이쉬고 작아지면 내쉬세요. 호흡법과 시간을 고르고 시작하면 됩니다</p></div>',
            '<div class="chips" id="pick">%s</div>' % "".join('<a class="chip" href="#" data-slug="%s" data-phases=\'%s\'>%s</a>' % (t["slug"], phases_json(t), esc(t["short"])) for t in TECH),
            timer(t0), ad(),
            '<h2 class="group-title">목적별로 고르기</h2><div class="card-grid">%s</div>' % "".join('<a class="card" href="/purpose/%s/"><b>%s</b><span>%s</span></a>' % (p["slug"], esc(p["name"]), esc(" → ".join(TBY[s]["short"] for s in p["slugs"]))) for p in PURPOSE),
            '<h2 class="group-title">호흡법 자세히 보기</h2><div class="card-grid">%s</div>' % "".join(tlink(t) for t in TECH),
            '<script src="/assets/js/breath.js"></script>']
    faq = [("호흡 타이머는 어떻게 쓰나요?", "호흡법을 고른 뒤 시간을 정하고 시작을 누르세요. 원이 커지는 동안 들이쉬고, 작아지는 동안 내쉬며, 안내 문구를 따라 합니다."),
           ("몇 분 하면 되나요?", "처음에는 1~3분으로 시작하세요. 편안하면 5분까지 늘려도 됩니다."),
           ("어지러우면 어떻게 하나요?", "즉시 멈추고 평소처럼 숨 쉬세요. 숨을 멈추는 구간이 있는 호흡은 처음에 짧게 시작하세요. 증상이 계속되면 전문가와 상담하세요.")]
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": "우아호흡", "url": BASE + "/"}]
    write("/", layout("/", "호흡 타이머 - 4-7-8·박스·복식호흡 따라 하기 | 우아호흡", "화면 애니메이션을 따라 숨 쉬는 무료 호흡 타이머. 복식호흡·4-7-8·박스 호흡 등 6가지를 목적별로 연습하세요.", "\n".join(body), faq, None, "website", ld), "1.0")
    body = ['<div class="page-head"><h1>호흡 연습 가이드</h1></div>', ad(),
            '<h2 class="group-title">기본 자세</h2><ul class="lead"><li>허리를 편하게 펴고 의자에 앉거나 등을 대고 눕습니다.</li><li>어깨와 턱, 이마의 힘을 뺍니다.</li><li>숨은 코로 들이쉬는 것을 기본으로 하되 편한 쪽을 따르세요.</li></ul>',
            '<h2 class="group-title">시작하는 요령</h2><ul class="lead"><li>처음에는 1~3분, 하루 1~2번이면 충분합니다.</li><li>길이에 집착하지 말고 편안한 범위에서 비율만 유지하세요.</li><li>어지럽거나 손발이 저리면 즉시 평소 호흡으로 돌아옵니다.</li></ul>',
            '<div class="note-box">이 사이트는 이완과 휴식을 위한 일반 안내이며 질병의 진단·치료를 대신하지 않습니다. 심장·호흡기 질환이 있거나 임신 중이면 시작 전에 의사와 상담하세요. 기분이 계속 무겁거나 힘들면 정신건강 상담전화(1577-0199)나 자살예방상담전화(109)를 이용하세요.</div>']
    write("/guide/", layout("/guide/", "호흡 연습 가이드 - 자세와 시작 요령", "호흡 연습의 기본 자세, 시작 요령, 주의할 점을 정리했습니다.", "\n".join(body), None, [("홈", "/"), ("이용 안내", "/guide/")]), "0.4")
    write("/about/", layout("/about/", "안내", "우아호흡 소개", '<div class="page-head"><h1>안내</h1></div><p class="lead">우아호흡은 회원가입 없이 쓰는 호흡 타이머입니다. 화면 애니메이션과 부드러운 소리(브라우저에서 직접 합성)는 모두 자체 제작이며 외부 음원·영상을 사용하지 않습니다. 연습 시간은 이 기기의 브라우저에만 저장되고 서버로 전송되지 않습니다.</p>', None, [("홈", "/"), ("안내", "/about/")]), "0.3")
    write("/privacy/", layout("/privacy/", "개인정보처리방침", "우아호흡 개인정보처리방침", '<div class="page-head"><h1>개인정보처리방침</h1></div><p class="lead">우아호흡은 회원가입·로그인 없이 이용하며 개인정보를 수집하지 않습니다. 연습 시간은 브라우저에만 저장됩니다. 사이트 개선을 위해 Google Analytics를 사용하고, 광고 게재를 위해 Google AdSense를 사용하며 이 과정에서 쿠키가 사용될 수 있습니다.</p>', None, [("홈", "/"), ("개인정보처리방침", "/privacy/")]), sitemap=False)
    shutil.copytree(ROOT / "assets", OUT / "assets")
    for nf in ROOT.glob("naver*.html"):
        shutil.copy(nf, OUT / nf.name)
    urls = "".join("<url><loc>%s%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>" % (BASE, q(p), TODAY.isoformat(), pr) for p, pr in WRITTEN)
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">%s</urlset>\n' % urls, encoding="utf-8")
    (OUT / "robots.txt").write_text("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % BASE, encoding="utf-8")
    (OUT / "CNAME").write_text("wooabreath.wooahouse.com\n", encoding="utf-8")
    (OUT / "404.html").write_text(layout("/404.html", "페이지를 찾을 수 없습니다", "요청한 페이지를 찾을 수 없습니다.", '<div class="page-head"><h1>페이지를 찾을 수 없습니다</h1></div><div class="chips"><a class="chip" href="/">홈으로</a><a class="chip" href="/technique/">호흡법</a></div>', None, None, noindex=True), encoding="utf-8")
    print("페이지", len(WRITTEN), "(sitemap)")


if __name__ == "__main__":
    build()
