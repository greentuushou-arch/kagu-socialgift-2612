// 家具のソムリエ ソーシャルギフト特集
(function () {
  'use strict';

  var ITEM_BASE = 'https://item.rakuten.co.jp/sommelier/';
  var GIFT_QUERY = '/?gift=social'; // ソーシャルギフト購入への導線
  var CAMPAIGN_END = new Date('2027-01-06T09:59:00+09:00');

  // 掲載商品はいずれも isSocialGift:true を確認済み(2026/12/12)。T-fal は価格を書かない(price なし)
  var KADEN = [
    { id: 'goods-01829', who: '料理好きのふたりに', name: 'ラッセルホブス エアフライオーブン', price: 16500, from: true },
    { id: 'goods-01649', who: '食卓が華やぐ', name: 'ラッセルホブス 電動ミル ソルト＆ペッパー ミニ 2本セット', price: 8800 },
    { id: 'goods-01917', who: 'ふたりの朝に', name: 'ラッセルホブス 全自動カフェドリップ', price: 29700 },
    { id: 'goods-01115', who: 'お茶好きの方に', name: '象印 スタン 電気ポット 1.2L', price: 16830 },
    { id: 'goods-01834', who: 'みんなが集まる新居に', name: '象印 スタン ホットプレート', price: 24750 },
    { id: 'goods-01918', who: 'ふたり暮らしに', name: 'ラッセルホブス キュービックホットプレート', price: 13200 },
    { id: 't-fal-339', who: 'カフェ好きの方に', name: 'ティファール コーヒーメーカー クイックレマ' },
    { id: 't-fal-335', who: '毎朝の身支度に', name: 'ティファール 衣類スチーマー ピュアポップ' }
  ];

  var ZAKKA = [
    { id: 'ymj-01021', who: '部屋干しが多い方に', name: '山崎実業 折り畳み室内物干し タワー', price: 12100 },
    { id: 'ymj-01130', who: 'キッチンを広く使いたい方に', name: '山崎実業 キッチン家電下引き出し＆スライドテーブル タワー', price: 12650 },
    { id: 'ymj-01044', who: 'すっきり見せたいキッチンに', name: '山崎実業 隠せる調味料ラック タワー 2段', price: 15950 },
    { id: 'ymj-01390', who: '生活感を隠したい方に', name: '山崎実業 目隠しワゴン タワー L', price: 13750 },
    { id: 'ymj-01447', who: '室内干しをもっと便利に', name: '山崎実業 ウォール折り畳み物干し竿ホルダー タワー 2個組', price: 6820 },
    { id: 'ymj-01573', who: '玄関やデスクまわりに', name: '山崎実業 ウォールプリントスチールパネル タワー L', price: 3850 },
    { id: 'goods-01199', who: '毎日のお茶に', name: '野田琺瑯 アムケトル 2.0L', price: 5779 },
    { id: 'goods-373', who: '新しいお部屋の香りに', name: 'メルシーユー リードディフューザー', price: 2860 }
  ];

  // コレールのフライパン、ティファールのフライパンセット(T-falは価格を書かない)
  var KITCHEN = [
    { id: 'goods-01500', who: '毎日の炒めものに', name: 'コレール IHフライパン 26cm', price: 13200, from: true },
    { id: 'goods-01646', who: '大きめが便利な方に', name: 'コレール フライパン 28cm', price: 14300, from: true },
    { id: 'goods-01499', who: '煮ものや揚げものにも', name: 'コレール IHウォックパン 24cm', price: 13200, from: true },
    { id: 'goods-01498', who: 'ひとり分のおかずに', name: 'コレール IHフライパン 20cm', price: 9900, from: true },
    { id: 't-fal-197', who: '重ねて収納できる', name: 'ティファール インジニオ・ネオ フレンチロースト セット9' },
    { id: 't-fal-344', who: 'やさしい色のキッチンに', name: 'ティファール インジニオ・ネオ フレーズグレー セット9' },
    { id: 't-fal-164', who: 'IHのお家に', name: 'ティファール インジニオ・ネオ IHステンレス・アンリミテッド セット9' },
    { id: 't-fal-191', who: 'IHのふたり暮らしに', name: 'ティファール インジニオ・ネオ IHブルーマーキーズ・アンリミテッド セット6' }
  ];

  // FVのスマホ内で流す会話
  var CHATS = [
    { to: 'ゆか', say: '新居おめでとう！<br>ささやかだけど引っ越し祝い', img: 'goods-01649', reply: 'わぁ、ほしかったやつ！' },
    { to: '田中先輩', say: 'ご結婚おめでとうございます！<br>おふたりの朝に', img: 'goods-01917', reply: 'ありがとう！毎朝使うね' },
    { to: 'けんた', say: '引っ越しおつかれ！<br>新しい部屋で使って', img: 'ymj-01021', reply: '助かる！ちょうど探してた' }
  ];

  var TIMING = { typing: 900, gift: 900, reply: 1100, hold: 2800 };
  var DAY_MS = 86400000;
  var HOUR_MS = 3600000;
  var MINUTE_MS = 60000;
  var SECOND_MS = 1000;

  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.add('js');

  function el(tag, cls, html) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    if (html) node.innerHTML = html;
    return node;
  }

  function yen(n) { return n.toLocaleString('ja-JP'); }

  function priceHtml(item) {
    if (!item.price) return '<p class="card__ask">価格は商品ページで</p>';
    return '<p class="card__price"><b>' + yen(item.price) + '</b>円' + (item.from ? '〜' : '') + '</p>';
  }

  function card(item) {
    var a = el('a', 'card reveal');
    a.href = ITEM_BASE + item.id + GIFT_QUERY;
    a.innerHTML =
      '<div class="card__img"><img src="images/' + item.id + '.jpg" alt="' + item.name + '" width="640" height="640" loading="lazy"></div>' +
      '<p class="card__who">' + item.who + '</p>' +
      '<p class="card__name">' + item.name + '</p>' +
      priceHtml(item);
    return a;
  }

  function render(id, items) {
    var grid = document.getElementById(id);
    items.forEach(function (item) { grid.appendChild(card(item)); });
  }

  function giftBubble(c) {
    return el('div', 'msg-gift',
      '<img src="images/' + c.img + '.jpg" alt="">' +
      '<p>ギフトが届きました</p><span>ギフトを受け取る</span>');
  }

  function startChat() {
    var chat = document.getElementById('chat');
    var name = document.getElementById('chatName');
    var index = 0;

    if (reduceMotion) {
      chat.appendChild(el('div', 'msg msg-me', CHATS[0].say));
      chat.appendChild(giftBubble(CHATS[0]));
      chat.appendChild(el('div', 'msg msg-you', CHATS[0].reply));
      return;
    }

    function play() {
      var c = CHATS[index];
      index = (index + 1) % CHATS.length;
      chat.innerHTML = '';
      name.textContent = c.to;
      var typing = el('div', 'typing', '<i></i><i></i><i></i>');
      chat.appendChild(typing);
      setTimeout(function () {
        chat.removeChild(typing);
        chat.appendChild(el('div', 'msg msg-me', c.say));
      }, TIMING.typing);
      setTimeout(function () { chat.appendChild(giftBubble(c)); }, TIMING.typing + TIMING.gift);
      setTimeout(function () { chat.appendChild(el('div', 'msg msg-you', c.reply)); },
        TIMING.typing + TIMING.gift + TIMING.reply);
      setTimeout(play, TIMING.typing + TIMING.gift + TIMING.reply + TIMING.hold);
    }
    play();
  }

  function pad(n) { return (n < 10 ? '0' : '') + n; }

  function countdownHtml(remain) {
    var days = Math.floor(remain / DAY_MS);
    var hours = Math.floor((remain % DAY_MS) / HOUR_MS);
    var minutes = Math.floor((remain % HOUR_MS) / MINUTE_MS);
    var seconds = Math.floor((remain % MINUTE_MS) / SECOND_MS);
    return '<span class="cd-label">終了まで</span>' +
      (days > 0 ? '<b>' + days + '</b>日' : '') +
      '<b>' + pad(hours) + '</b>時間<b>' + pad(minutes) + '</b>分<b>' + pad(seconds) + '</b>秒';
  }

  function startCountdown() {
    var nodes = document.querySelectorAll('[data-cd]');
    var timer;
    function tick() {
      var remain = CAMPAIGN_END - new Date();
      if (remain <= 0) {
        nodes.forEach(function (n) { n.innerHTML = ''; });
        clearInterval(timer);
        return;
      }
      var html = countdownHtml(remain);
      nodes.forEach(function (n) { n.innerHTML = html; });
    }
    tick();
    timer = setInterval(tick, SECOND_MS);
  }

  function startReveal() {
    var nodes = document.querySelectorAll('.reveal');
    if (!('IntersectionObserver' in window)) {
      nodes.forEach(function (n) { n.classList.add('in'); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.classList.add('in');
        io.unobserve(e.target);
      });
    }, { threshold: 0.12 });
    nodes.forEach(function (n) { io.observe(n); });
  }

  function startFloatCta() {
    var cta = document.getElementById('floatCta');
    var fv = document.querySelector('.fv');
    var foot = document.querySelector('.foot');
    function update() {
      var pastFv = window.scrollY > fv.offsetTop + fv.offsetHeight * 0.5;
      var atFoot = foot.getBoundingClientRect().top < window.innerHeight;
      cta.classList.toggle('show', pastFv && !atFoot);
    }
    window.addEventListener('scroll', update, { passive: true });
    update();
  }

  render('gridKaden', KADEN);
  render('gridZakka', ZAKKA);
  render('gridKitchen', KITCHEN);
  startChat();
  startCountdown();
  startReveal();
  startFloatCta();
})();
