// SIMPLE mode (START-AI-EDITOR.bat / --simple): only preview, Claude box and the timeline.
(function () {
  host.invoke('env').then(env => {
    if (!env.simple) return;
    document.documentElement.classList.add('simple');
    try { applyEdition('lite'); } catch (e) {}
    const openClaude = () => { try { switchTab('right', 'claude'); } catch (e) {} };
    openClaude();
    const ta = document.getElementById('chatText');
    if (ta) ta.placeholder = 'Write what to make. E.g.: Turn this clip into a 30 s reel, captions by the rules, B-roll in 2 places, music under the voice.';
    // live status pill above the timeline
    const tl = document.getElementById('timeline');
    const pill = document.createElement('div'); pill.className = 'simple-status'; pill.innerHTML = '<i></i><span>Claude dela…</span>';
    if (tl) tl.appendChild(pill);
    const label = { get_project: 'bere projekt', list_media: 'pregleduje posnetke', view_media: 'gleda posnetke', edit: 'gradi na timelinu', look_at: 'preverja kadre',
      generate_music: 'ustvarja glasbo', list_sfx: 'izbira zvočne efekte', set_style: 'določa stil', set_storyboard: 'piše storyboard', add_files: 'uvaža datoteke',
      enhance_speech: 'čisti govor', transcribe: 'prepisuje govor' };
    host.on('ai-event', e => {
      if (e.type === 'tool') {
        const n = String(e.name || '').replace(/^mcp__takeframe__/, '');
        pill.querySelector('span').textContent = 'Claude ' + (label[n] || n) + (e.input && e.input.summary ? ': ' + e.input.summary : '') + '…';
        pill.classList.add('on');
        if (n === 'edit' && e.input && e.input.ops) {
          // jump the playhead to where Claude is working, so you watch it build
          const ts = e.input.ops.map(o => (o.clip && o.clip.start) ?? o.start ?? o.t).filter(v => typeof v === 'number');
          if (ts.length) setTimeout(() => { try { seek(Math.max(...ts)); } catch (err) {} }, 120);
        }
      }
      if (e.type === 'done') { pill.classList.remove('on'); openClaude(); }
    });
    document.addEventListener('click', ev => { if (ev.target.closest && ev.target.closest('#btnHome')) setTimeout(openClaude, 200); });
  }).catch(() => {});
})();
