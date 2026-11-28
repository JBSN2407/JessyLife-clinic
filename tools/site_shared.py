"""Shared snippets injected into every JessyLife page."""

PHONE_INTL = "+233201300714"
PHONE_DISP = "+233 20 130 0714"
WA = "https://wa.me/233201300714"
BOOK = "https://docs.google.com/forms/d/e/1FAIpQLSdRnCmRJ_JcGDqiNYpc3UVLM0PdYHo48b-zDK2YdBogLr6G9Q/viewform"
STORIES_PAGE = "jessylife-patient-stories.html"

HEAD_ICONS = """<link rel="icon" href="favicon.ico?v=2" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32x32.png?v=2">
<link rel="icon" type="image/png" sizes="16x16" href="favicon-16x16.png?v=2">
<link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png?v=2">
<link rel="manifest" href="site.webmanifest?v=2">
<meta name="theme-color" content="#0CA7A9">
"""

# Follows the device's light/dark setting automatically. A tap on the theme
# button overrides it for the current visit only, so the next visit follows
# the device again.
THEME_BOOT = """<script>(function(){var d=document.documentElement,m=window.matchMedia&&matchMedia('(prefers-color-scheme: dark)'),o=null;try{o=sessionStorage.getItem('jl-theme');localStorage.removeItem('jl-theme')}catch(e){}d.dataset.theme=o||(m&&m.matches?'dark':'light');window.jlTheme={set:function(t){d.dataset.theme=t;try{sessionStorage.setItem('jl-theme',t)}catch(e){}document.dispatchEvent(new Event('jl-theme'))},toggle:function(){this.set(d.dataset.theme==='dark'?'light':'dark')}};if(m){var f=function(e){var s=null;try{s=sessionStorage.getItem('jl-theme')}catch(_){}if(!s){d.dataset.theme=e.matches?'dark':'light';document.dispatchEvent(new Event('jl-theme'))}};m.addEventListener?m.addEventListener('change',f):m.addListener(f)}})()</script>
"""

ICON = {
    "facebook": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 3h-2.5A3.5 3.5 0 0 0 9 6.5V10H6.5v3.5H9V21h3.5v-7.5H15l.5-3.5h-3V7a1 1 0 0 1 1-1H15z"/></svg>',
    "instagram": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r=".6" fill="currentColor"/></svg>',
    "tiktok": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5"/><path d="M14 3c.4 2.6 2.3 4.4 5 4.6"/></svg>',
    "whatsapp": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l1.3-3.9A8 8 0 1 1 8 18.8z"/><path d="M9 8.5c0 3.5 2.5 6.5 6.5 6.5l1-1.6-2.1-1-1 1c-1.2-.5-2.2-1.5-2.8-2.8l1-1-1-2.1z"/></svg>',
}

FOOTER_CSS = """
/* ===== JESSYLIFE SHARED FOOTER + CHAT (jl-) ===== */
.jl-footer{display:block;position:relative;z-index:1;justify-content:initial;gap:0;background:#062b2a;color:#e9f3ef;padding:56px 28px 90px;border-top:4px solid #F28C28;font-family:'Avenir Next','Inter',Arial,sans-serif;text-align:left}
.jl-footer *{box-sizing:border-box}
.jl-fgrid{max-width:1240px;margin:0 auto;display:grid;grid-template-columns:1.35fr .9fr 1fr 1.05fr 1.25fr;gap:32px}
.jl-flogo{display:inline-block;margin-bottom:14px}.jl-flogo img{display:block;width:210px;max-width:100%;height:auto}
.jl-fcol h3{display:inline-block;margin:0 0 16px;padding-bottom:9px;border-bottom:2px solid #F28C28;font:700 13.5px/1.2 'Luxia','Avant Garde','Century Gothic','Jost',sans-serif;letter-spacing:.07em;text-transform:uppercase;color:#fff}
.jl-fcol p,.jl-fcol li,.jl-fcol a{margin:0;font-size:13px;line-height:1.75;color:#c5d9d3;text-decoration:none}
.jl-fcol ul{list-style:none;margin:0;padding:0;display:grid;gap:4px}
.jl-fcol a:hover{color:#F28C28}
.jl-social{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.jl-social a{display:inline-flex;align-items:center;gap:7px;min-height:36px;padding:0 13px;border:1px solid rgba(255,255,255,.24);border-radius:30px;font-size:12px;color:#e9f3ef;transition:border-color .2s,color .2s}
.jl-social a:hover{border-color:#F28C28;color:#F28C28}
.jl-social svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.jl-news p{margin-bottom:0}
.jl-news form{display:flex;flex-direction:column;gap:10px;margin-top:12px}
.jl-news label{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.jl-news input{width:100%;min-height:44px;padding:0 14px;border-radius:10px;border:1px solid rgba(255,255,255,.25);background:rgba(255,255,255,.06);color:#fff;font:inherit;font-size:14px}
.jl-news input::placeholder{color:#8fa9a2}
.jl-news input:focus{outline:2px solid #F28C28;outline-offset:1px}
.jl-news button{min-height:44px;border:0;border-radius:999px;background:#F28C28;color:#102f2d;font:700 13px/1 'Avenir Next','Inter',Arial,sans-serif;letter-spacing:.04em;cursor:pointer;transition:background .2s}
.jl-news button:hover{background:#ffad55}
.jl-news .jl-nmsg{min-height:1.4em;font-size:12px;line-height:1.5;color:#f5b66f}
.jl-fbottom{max-width:1240px;margin:34px auto 0;padding-top:18px;border-top:1px solid rgba(255,255,255,.15);display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px 24px;font-size:12px;color:#a9c1b9}
.jl-fbottom a{color:#a9c1b9;text-decoration:none}.jl-fbottom a:hover{color:#F28C28}
.jl-chat{position:fixed;right:22px;bottom:22px;z-index:99;display:flex;align-items:center;gap:10px;padding:13px 18px;border-radius:999px;background:#16875e;color:#fff!important;text-decoration:none;box-shadow:0 8px 28px rgba(0,0,0,.25);font:700 14px/1 'Avenir Next','Inter',Arial,sans-serif;transition:background .2s,transform .2s}
.jl-chat:hover{background:#0d704b;transform:translateY(-2px)}
.jl-chat svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
@media(max-width:1100px){.jl-fgrid{grid-template-columns:repeat(3,1fr)}.jl-fbrand{grid-column:1/-1}}
@media(max-width:700px){.jl-fgrid{grid-template-columns:1fr 1fr}.jl-news{grid-column:1/-1}}
@media(max-width:620px){.jl-chat{right:14px;bottom:14px;padding:12px 15px}}
@media(max-width:480px){.jl-fgrid{grid-template-columns:1fr}.jl-chat span{display:none}.jl-chat{padding:14px}}
"""


def footer(home="index.html", stories_attr=None):
    """home: prefix for index anchors ('' on the home page itself)."""
    h = home
    stories = stories_attr or f'href="{STORIES_PAGE}"'
    return f"""
<footer class="jl-footer" id="site-footer">
  <div class="jl-fgrid">
    <div class="jl-fcol jl-fbrand">
      <a class="jl-flogo" href="index.html" aria-label="JessyLife home"><img src="assets/logo/jessylife-logo-light.png" alt="JessyLife Physiotherapy and Rehabilitation Clinic" width="1051" height="273" loading="lazy"></a>
      <p>Supporting movement, independence and better living through professional rehabilitation and therapy.</p>
      <div class="jl-social">
        <a href="https://www.facebook.com/738827165976476" target="_blank" rel="noopener" aria-label="JessyLife on Facebook">{ICON['facebook']}<span>Facebook</span></a>
        <a href="https://www.instagram.com/jessylife_clinic/" target="_blank" rel="noopener" aria-label="JessyLife on Instagram">{ICON['instagram']}<span>Instagram</span></a>
        <a href="https://www.tiktok.com/@jessylife_clinic" target="_blank" rel="noopener" aria-label="JessyLife on TikTok">{ICON['tiktok']}<span>TikTok</span></a>
        <a href="{WA}" target="_blank" rel="noopener" aria-label="JessyLife on WhatsApp">{ICON['whatsapp']}<span>WhatsApp</span></a>
      </div>
    </div>
    <div class="jl-fcol">
      <h3>Useful Links</h3>
      <ul><li><a href="{h or 'index.html'}#home">Home</a></li><li><a href="S.html">Our Services</a></li><li><a href="clinic/">Our Clinic</a></li><li><a href="blog/">Health Education</a></li><li><a {stories}>Patient Stories</a></li><li><a href="{h}#facilities">Our Facilities</a></li><li><a href="{h}#branches">Our Branches</a></li><li><a href="{h}#contact">Contact Us</a></li><li><a href="{BOOK}" target="_blank" rel="noopener">Book an Appointment</a></li></ul>
    </div>
    <div class="jl-fcol">
      <h3>Specialised Services</h3>
      <ul><li>Neuro &amp; Orthopaedic Clinic</li><li>Corporate Health Services</li><li>Occupational Assessments</li><li>Private Health Insurance Services</li><li>Ergonomic Assessments</li><li>Company Clinic Services</li><li>Portable Clinic Services</li></ul>
    </div>
    <div class="jl-fcol">
      <h3>Hours &amp; Location</h3>
      <ul><li>Mon &ndash; Fri: 8:00 am &ndash; 5:00 pm</li><li>Saturday: Appointment only</li><li>Home services: 7:00 am &ndash; 9:00 pm</li><li>Achimota Branch</li><li>10 Bus Avenue, Achimota, Accra, Ghana</li><li><a href="tel:{PHONE_INTL}">{PHONE_DISP}</a></li><li><a href="https://www.google.com/maps/search/?api=1&amp;query=JessyLife+Physiotherapy+and+Rehabilitation+Clinic+10+Bus+Avenue+Achimota+Accra" target="_blank" rel="noopener">View on Google Maps &#8599;</a></li></ul>
    </div>
    <div class="jl-fcol jl-news">
      <h3>Newsletter</h3>
      <p>Recovery tips, clinic news and health events, straight to your inbox. No spam.</p>
      <form novalidate>
        <label for="jl-email">Email address</label>
        <input id="jl-email" name="email" type="email" inputmode="email" autocomplete="email" placeholder="Your email address" required>
        <button type="submit">Subscribe</button>
        <p class="jl-nmsg" role="status" aria-live="polite"></p>
      </form>
    </div>
  </div>
  <div class="jl-fbottom"><span>&copy; <span class="jl-year">2026</span> JessyLife Physiotherapy &amp; Rehabilitation Clinic. All rights reserved.</span><span><a href="#" data-top>Back to top &uarr;</a></span></div>
</footer>
"""


CHAT = f"""<a class="jl-chat" href="{WA}?text=Hello%20JessyLife%2C%20I%20would%20like%20to%20make%20an%20enquiry." target="_blank" rel="noopener" aria-label="Message JessyLife on WhatsApp">{ICON['whatsapp']}<span>Message Us</span></a>
"""

FOOTER_JS = """<script>
/* ===== Shared footer: year, back to top, newsletter =====
   NEWSLETTER_ENDPOINT: paste a form-post URL (Formspree, Mailchimp, Google Form
   ".../formResponse") and set NEWSLETTER_FIELD to its email field name
   (e.g. "entry.123456789" for Google Forms). Left empty, sign-ups are sent to
   the clinic's WhatsApp so no subscriber is lost. */
(function(){
  var NEWSLETTER_ENDPOINT='', NEWSLETTER_FIELD='email';
  document.querySelectorAll('.jl-year').forEach(function(e){e.textContent=new Date().getFullYear()});
  document.querySelectorAll('[data-top]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();window.scrollTo({top:0,behavior:'smooth'});document.querySelectorAll('.ov.on').forEach(function(o){o.scrollTo({top:0,behavior:'smooth'})})})});
  document.querySelectorAll('.jl-news form').forEach(function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();var em=f.email.value.trim(),m=f.querySelector('.jl-nmsg');
      if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(em)){m.textContent='Please enter a valid email address.';f.email.focus();return}
      if(NEWSLETTER_ENDPOINT){
        var b=new URLSearchParams();b.append(NEWSLETTER_FIELD,em);
        fetch(NEWSLETTER_ENDPOINT,{method:'POST',mode:'no-cors',body:b}).then(function(){m.textContent='Thank you! You are now subscribed.';f.reset()}).catch(function(){m.textContent='Sorry, something went wrong. Please try again.'});
      }else{
        window.open('""" + WA + """?text='+encodeURIComponent('Hello JessyLife, please add '+em+' to your newsletter mailing list.'),'_blank','noopener');
        m.textContent='Thank you! Send the WhatsApp message that just opened to confirm.';f.reset();
      }
    });
  });
})();
</script>
"""
