"""Games の一覧のページ（/games/。6言語）の文言。tools/build_games.py が読む。
親ページ（happytaro0103.github.io）の tools/legal_content.py から写した。"""

# トップページ（親ページ）の文言（5言語。簡体字は繁体字から t2s.py で作る）
# site: サイト名（全言語で Games） / tag: タイトルで名前の後ろに付ける説明（検索結果・タブ用） / desc: 検索用の説明文 / apps: [アプリ名, 一覧の説明] をブラックジャック・バカラ・ポーカーの順 / note: 注意書き（\n の位置で改行してよい）
HOME = {
  'ja': dict(site='Games', tag='テーブルゲームのルールと確率の練習',
    desc='ゲームのルールと確率を、問題を解いて学べる無料のトレーナー集。ブラックジャック（基本戦略）、バカラ（点数の数え方と3枚目のルール）、ポーカー（テキサスホールデムの判断）があり、どれも6言語に対応しています。',
    apps=[['ブラックジャック', 'ヒットやスタンドなど、|どの判断が正しいかを|問題を解いて覚える。|実戦練習・|戦略表・|解説つき'],
          ['バカラ', '点数の数え方と|3枚目のルールを、|問題を解いて覚える。|実戦練習・|解説つき'],
          ['ポーカー', '参加するか降りるかなど、|どの判断がよいかを|問題を解いて覚える。|実戦練習・|ハンド表・|解説つき']],
    about='テーブルゲームのルールと判断を、|問題を解きながら覚える|無料の練習サイトです。|間違えた問題は|復習で何度でも|練習できます。|お金は賭けず、|登録もいりません。',
    note='学習・娯楽目的の情報サイトです。|ギャンブルを勧めるものではありません。'),
  'en': dict(site='Games', tag='Practice Table Game Rules and Odds',
    desc="Free trainers for learning game rules and odds by answering questions: Blackjack (basic strategy), Baccarat (counting points and the third-card rules) and Poker (Texas Hold'em decisions), all in six languages.",
    apps=[['Blackjack', 'Learn the right play — hit, stand and more — by answering questions. With practice play, a strategy chart and guides'],
          ['Baccarat', 'Learn how to count points and the third-card rules by answering questions. With practice play and guides'],
          ['Poker', "Learn when to play or fold in Texas Hold'em by answering questions. With live play, a hand chart and guides"]],
    about='Free practice for table games. Answer questions to learn the right decisions and review your mistakes. No money, no sign-up.',
    note='A site for learning and entertainment. |It does not encourage gambling.'),
  'es': dict(site='Games', tag='Practica las reglas y probabilidades del blackjack, el baccarat y el póquer',
    desc="Entrenadores gratuitos para aprender las reglas y probabilidades de los juegos respondiendo preguntas: Blackjack (estrategia básica), Baccarat (puntos y reglas de la tercera carta) y Póker (decisiones de Texas Hold'em), todos en seis idiomas.",
    apps=[['Blackjack', 'Aprende la jugada correcta —pedir, plantarse y más— respondiendo preguntas. Con práctica de partida, tabla de estrategia y guías'],
          ['Baccarat', 'Aprende a contar los puntos y las reglas de la tercera carta respondiendo preguntas. Con práctica en vivo y guías'],
          ['Póker', "Aprende cuándo jugar o retirarte en Texas Hold'em respondiendo preguntas. Con práctica en vivo, tabla de manos y guías"]],
    about='Práctica gratuita: responde preguntas y repasa tus errores. Sin dinero ni registro.',
    note='Sitio de aprendizaje y entretenimiento. |No fomenta los juegos de azar.'),
  'zh-Hant': dict(site='Games', tag='桌台遊戲規則與機率練習',
    desc='透過解題學習遊戲規則與機率的免費練習工具。提供21點（基本策略）、百家樂（點數算法與第三張牌規則）與撲克（德州撲克的判斷），皆支援6種語言。',
    apps=[['21點', '透過解題，|學會要牌、停牌等|正確的判斷。|附實戰練習、|策略表與解說'],
          ['百家樂', '透過解題，|學會點數的算法與|第三張牌的規則。|附實戰練習與解說'],
          ['撲克', '透過解題，|學會德州撲克中|參與或棄牌等|判斷。|附實戰練習、|起手牌表與解說']],
    about='透過解題，|記住桌台遊戲的|規則與判斷的|免費練習網站。|答錯的題目|可以在複習中|反覆練習。|不需下注金錢，|也不需註冊。',
    note='本站為學習與娛樂目的的資訊網站，|並非鼓勵賭博。'),
  'ko': dict(site='Games', tag='테이블 게임 규칙과 확률 연습',
    desc='문제를 풀면서 게임의 규칙과 확률을 배우는 무료 트레이너 모음입니다. 블랙잭(기본 전략), 바카라(점수 계산법과 세 번째 카드 규칙), 포커(텍사스 홀덤의 판단)가 있으며, 모두 6개 언어를 지원합니다.',
    apps=[['블랙잭', '문제를 풀면서 히트·스탠드 등 올바른 판단을 익힙니다. 실전 연습·전략표·해설 포함'],
          ['바카라', '문제를 풀면서 점수 계산법과 세 번째 카드 규칙을 익힙니다. 실전 연습·해설 포함'],
          ['포커', '문제를 풀면서 텍사스 홀덤에서 참여할지 폴드할지 등의 판단을 익힙니다. 실전 연습·핸드 표·해설 포함']],
    about='문제를 풀면서 테이블 게임의 규칙과 판단을 익히는 무료 연습 사이트입니다. 틀린 문제는 복습에서 몇 번이든 연습할 수 있습니다. 돈을 걸지 않으며 회원 가입도 필요 없습니다.',
    note='학습·오락 목적의 정보 사이트입니다. |도박을 권하지 않습니다.'),
}


# トップページの「解説記事」の欄（アプリの一覧の下）。各アプリの記事の目次（攻略ガイド・解説ガイド）の 1〜5 番の記事の題名を写したもの。
# アプリ側で題名・ファイル名を変えたら、ここも直す。arts は [アプリのフォルダ, 記事の目次のファイル, [[記事のファイル, 題名], …]]
GUIDES = {
  'ja': dict(head='解説記事', all='すべての記事を見る',
    arts=[
      ['blackjack', 'strategy-guide.html', [['blackjack-rules.html', 'ブラックジャックの基本ルール'], ['guide.html', '基本戦略（ベーシックストラテジー）とは'], ['hard-hands.html', 'ハードハンドの基本戦略'], ['soft-hands.html', 'ソフトハンドの基本戦略'], ['pairs.html', 'ペア（スプリット）の基本戦略']]],
      ['baccarat', 'guide.html', [['rules.html', 'バカラの基本ルール'], ['points.html', '点数の数え方'], ['third-card.html', '3枚目のルール'], ['house-edge.html', '控除率と確率'], ['variants.html', '手数料なしの変種とサイドベット']]],
      ['poker', 'strategy-guide.html', [['poker-rules.html', 'テキサスホールデムの基本ルール'], ['hand-rankings.html', '役の強さ（ハンドランキング）'], ['positions.html', 'ポジション（席）が大事な理由'], ['starting-hands.html', '参加する手の選び方（ハンド表の読み方）'], ['postflop.html', 'フロップ以降の考え方']]],
    ]),
  'en': dict(head='Guides', all='See all articles',
    arts=[
      ['blackjack', 'strategy-guide.html', [['blackjack-rules.html', 'Blackjack Rules for Beginners'], ['guide.html', 'What Is Blackjack Basic Strategy?'], ['hard-hands.html', 'Basic Strategy for Hard Hands'], ['soft-hands.html', 'Basic Strategy for Soft Hands'], ['pairs.html', 'Basic Strategy for Pairs (When to Split)']]],
      ['baccarat', 'guide.html', [['rules.html', 'Baccarat Basic Rules'], ['points.html', 'Counting Points'], ['third-card.html', 'The Third-Card Rule'], ['house-edge.html', 'House Edge and Odds'], ['variants.html', 'No-Commission Variants and Side Bets']]],
      ['poker', 'strategy-guide.html', [['poker-rules.html', "Texas Hold'em basic rules"], ['hand-rankings.html', 'Hand rankings'], ['positions.html', 'Why position matters'], ['starting-hands.html', 'Choosing hands to play (reading the hand chart)'], ['postflop.html', 'Playing after the flop']]],
    ]),
  'es': dict(head='Guías', all='Ver todos los artículos',
    arts=[
      ['blackjack', 'strategy-guide.html', [['blackjack-rules.html', 'Reglas del blackjack para principiantes'], ['guide.html', '¿Qué es la estrategia básica del blackjack?'], ['hard-hands.html', 'Estrategia básica para manos duras'], ['soft-hands.html', 'Estrategia básica para manos blandas'], ['pairs.html', 'Estrategia básica para parejas (cuándo separar)']]],
      ['baccarat', 'guide.html', [['rules.html', 'Reglas básicas del baccarat'], ['points.html', 'Cómo contar los puntos'], ['third-card.html', 'La regla de la tercera carta'], ['house-edge.html', 'Ventaja de la casa y probabilidades'], ['variants.html', 'Variantes sin comisión y apuestas laterales']]],
      ['poker', 'strategy-guide.html', [['poker-rules.html', "Reglas básicas del Texas Hold'em"], ['hand-rankings.html', 'Ranking de jugadas'], ['positions.html', 'Por qué importa la posición'], ['starting-hands.html', 'Cómo elegir las manos que juegas (leer la tabla de manos)'], ['postflop.html', 'Cómo jugar después del flop']]],
    ]),
  'zh-Hant': dict(head='解說文章', all='查看全部文章',
    arts=[
      ['blackjack', 'strategy-guide.html', [['blackjack-rules.html', '21點基本規則（新手入門）'], ['guide.html', '什麼是21點基本策略？'], ['hard-hands.html', '硬牌的基本策略'], ['soft-hands.html', '軟牌的基本策略'], ['pairs.html', '對子的基本策略（何時分牌）']]],
      ['baccarat', 'guide.html', [['rules.html', '百家樂的基本規則'], ['points.html', '點數的算法'], ['third-card.html', '第三張牌規則'], ['house-edge.html', '莊家優勢與機率'], ['variants.html', '免佣變種與邊注']]],
      ['poker', 'strategy-guide.html', [['poker-rules.html', '德州撲克的基本規則'], ['hand-rankings.html', '牌型大小'], ['positions.html', '為什麼位置很重要'], ['starting-hands.html', '如何選擇參與的手牌（起手牌表的看法）'], ['postflop.html', '翻牌以後的想法']]],
    ]),
  'ko': dict(head='해설 글', all='모든 글 보기',
    arts=[
      ['blackjack', 'strategy-guide.html', [['blackjack-rules.html', '블랙잭 기본 규칙 (초보자용)'], ['guide.html', '블랙잭 기본 전략(베이식 스트래티지)이란?'], ['hard-hands.html', '하드 핸드의 기본 전략'], ['soft-hands.html', '소프트 핸드의 기본 전략'], ['pairs.html', '페어(스플릿)의 기본 전략']]],
      ['baccarat', 'guide.html', [['rules.html', '바카라의 기본 규칙'], ['points.html', '점수 세는 법'], ['third-card.html', '세 번째 카드 규칙'], ['house-edge.html', '하우스 엣지와 확률'], ['variants.html', '노 커미션 변형과 사이드 베팅']]],
      ['poker', 'strategy-guide.html', [['poker-rules.html', '텍사스 홀덤의 기본 규칙'], ['hand-rankings.html', '족보의 강함(핸드 랭킹)'], ['positions.html', '포지션(자리)이 중요한 이유'], ['starting-hands.html', '참여할 패 고르는 법(핸드 표 읽는 법)'], ['postflop.html', '플롭 이후의 생각']]],
    ]),
}
