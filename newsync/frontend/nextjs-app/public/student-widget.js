/* Simple embeddable widget for NEWSYNC student feed.
  Usage:
  <div id="newsync-student-widget"></div>
  <script src="/student-widget.js"></script>
  <script>NEWSYNC_WIDGET.init({ mountId: 'newsync-student-widget', apiBase: 'http://localhost:8000' });</script>
*/
(function(global){
  const h = (tag, props, children=[]) => {
    const el = document.createElement(tag);
    Object.assign(el, props || {});
    children.forEach(ch => el.appendChild(typeof ch === 'string' ? document.createTextNode(ch) : ch));
    return el;
  };
  async function load(apiBase, limit){
    const res = await fetch(`${apiBase}/api/student-feed?limit=${limit||5}`);
    const data = await res.json();
    return data.items || [];
  }
  async function init({ mountId, apiBase, limit }){
    const mount = document.getElementById(mountId);
    if(!mount){ return; }
    mount.innerHTML = '';
    const items = await load(apiBase, limit||5);
    items.slice(0,5).forEach(a => {
      const card = h('div', { className: 'newsync-card', style: 'border:1px solid #ddd;border-radius:8px;padding:8px;margin:6px 0;font-family:system-ui,Arial;font-size:14px;' }, [
        h('div', { className: 'title', style: 'font-weight:600;margin-bottom:4px;' }, [a.title]),
        h('div', { className: 'bullet', style: 'color:#555;font-size:12px;margin-bottom:4px;' }, [ (a.bullets && a.bullets[0]) ? ('• ' + a.bullets[0]) : '' ]),
        h('a', { href: a.url, target: '_blank', rel: 'noopener noreferrer', style: 'color:#2563eb;text-decoration:none;font-size:12px;' }, ['Read more →'])
      ]);
      mount.appendChild(card);
    });
  }
  global.NEWSYNC_WIDGET = { init };
})(window);
