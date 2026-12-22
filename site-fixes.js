(function(){
  // כפתור תוכן העניינים: מתחבא בגלילה למטה כדי לא להסתיר תוכן, וחוזר בגלילה למעלה
  var ly = window.scrollY, tk = 0;
  window.addEventListener('scroll', function(){ if(tk) return; tk = requestAnimationFrame(function(){ tk = 0; var y = window.scrollY;
    if(Math.abs(y - ly) > 8){ document.body.classList.toggle('fab-away', y > ly && y > 200); ly = y; } }); }, {passive: true});
  // רווח לפני sin / cos / ln ... בנוסחאות
  function sp(){ var F = /^(sin|cos|tan|cot|tg|ctg|ln|log|arcsin|arccos|arctan|arctg|sinh|cosh|exp|lim|max|min|det|rank|dim|span|Span|Re|Im)$/;
    [].forEach.call(document.getElementsByTagName('mi'), function(m){ var t = m.textContent; if(t.length > 1 && F.test(t) && m.previousElementSibling) m.classList.add('fn-sp'); }); }
  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', sp); else sp();
})();
