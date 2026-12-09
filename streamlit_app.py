import os
import streamlit as st
from transformers import pipeline

st.set_page_config(page_title="IT Service Desk Copilot", layout="wide", page_icon="🎧")
MODEL_ID = os.environ.get("COPILOT_MODEL_ID", "slikd0t3x3/it-service-desk-copilot-model")
PRIORITIES = {"Routine request":"Low", "Single user blocked":"Medium", "Multiple users blocked":"High", "Organization-wide critical outage":"Critical"}

@st.cache_resource
def load_classifier(model_id):
    # CPU inference avoids competing with Gradio for GPU memory.
    return pipeline("text-classification", model=model_id, device=-1)

import time

SCENARIOS = {'IT Support': [('VPN authentication failure', 'Since installing the Windows update last night, my company VPN gets stuck at verifying credentials. Internet works normally and I can still access Outlook on the web.', 'Single user blocked'), ('New phone, no MFA access', 'I replaced my phone yesterday and no longer have the old Authenticator device. I cannot sign in to Teams or the company portal. Can someone reset my MFA registration?', 'Single user blocked'), ('New employee onboarding', 'Our new payroll analyst starts Monday. Please provision a laptop, Microsoft 365 account and access to the Finance shared drive. Manager approval is already recorded.', 'Routine request'), ('Laptop will not charge', 'My Dell Latitude shows plugged in but the battery is at 3%. I tried another outlet and rebooted. I cannot continue processing invoices.', 'Single user blocked'), ('Shared mailbox permissions', 'Please grant Send As access to the accounts payable mailbox for our new team member. Read access is already working.', 'Routine request'), ('Printer queue stuck', 'The third-floor printer shows jobs pending indefinitely. Three colleagues have the same problem, but the printer downstairs works.', 'Multiple users blocked')], 'Product Support': [('Report export unavailable', 'We upgraded to the Professional plan last week, but Export to Excel is still greyed out for our account administrators. Is this a licensing restriction?', 'Routine request'), ('Dashboard filters', 'How can I save a dashboard view that filters by both warehouse and product category? Selecting the second filter clears the first.', 'Routine request'), ('Mobile sync discrepancy', 'Orders edited in the desktop application are not appearing in the mobile app. I refreshed and signed back in, but the records still show yesterday’s values.', 'Single user blocked'), ('Incorrect invoice discount', 'Our invoice preview calculates the discount correctly, but the generated PDF displays a different total when multiple tax rates are used. We have paused sending invoices.', 'Multiple users blocked'), ('Recurring report delivery', 'Can your platform email our weekly inventory report to regional managers every Monday at 8 AM without anyone logging in?', 'Routine request'), ('Missing subscription features', 'Our Enterprise subscription was activated yesterday, but custom reporting and advanced analytics are missing from the admin menu.', 'Single user blocked')], 'Service Outages and Maintenance': [('Production booking portal down', 'All customers are receiving HTTP 503 errors when trying to complete reservations. Our call center confirms the issue affects every region and no bookings are going through.', 'Organization-wide critical outage'), ('Office connectivity outage', 'Everyone at our Portland office lost wired and wireless connectivity around 9 AM. Other branches are unaffected, and staff cannot access cloud applications.', 'Multiple users blocked'), ('Payment API degradation', 'Roughly one in three production payment requests has timed out since this morning. Several customers report failed checkout attempts; retries sometimes succeed.', 'Multiple users blocked'), ('Scheduled database maintenance', 'Please confirm whether Saturday’s database maintenance will interrupt API access in the European region so we can notify our customers.', 'Routine request'), ('Portal unavailable after maintenance', 'The production portal has not recovered after the overnight maintenance window. All users authenticate successfully but receive a blank screen.', 'Organization-wide critical outage'), ('Slow customer portal', 'Pages that normally load in two seconds now take 30–45 seconds. Users across several departments report the same behavior.', 'Multiple users blocked')], 'Technical Support': [('REST API authorization error', 'Our Python integration receives HTTP 401 from /api/v2/customers despite a fresh OAuth token with the documented scopes. The same request worked yesterday.', 'Single user blocked'), ('SAML audience mismatch', 'We configured SSO with Microsoft Entra ID, but employees receive an invalid audience error. The entity ID and ACS URL appear to match the configuration guide.', 'Multiple users blocked'), ('Webhook delivery failure', 'Order confirmation events stopped reaching our endpoint after a reverse proxy update. The delivery logs show repeated HTTP 403 responses.', 'Multiple users blocked'), ('TLS certificate verification', 'Our Java client throws PKIX path building failed after your certificate renewal. Browser access works and our integration uses a custom trust store.', 'Single user blocked'), ('Container startup failure', 'Our staging deployment enters CrashLoopBackOff immediately after rollout. Logs report that DATABASE_URL is missing, although the secret exists.', 'Single user blocked'), ('LDAP synchronization failure', 'New directory users are not appearing in the application. The sync log reports LDAP error 49 after we rotated the service account password.', 'Multiple users blocked')], 'Additional tests — outside trained queues': [('Billing: duplicate charge', 'We were charged twice for the same annual subscription. Both transactions have settled. Please investigate and issue a refund.', 'Routine request'), ('Sales: enterprise pricing', 'We are evaluating your platform for 350 employees. Could you send licensing options and arrange a product demonstration?', 'Routine request'), ('Security: suspicious sign-in', 'Our administrator received a successful sign-in alert from an unfamiliar country. The employee denies initiating the session. Please investigate.', 'Single user blocked'), ('Ambiguous: stopped working', 'It was working yesterday and now it is not. I have restarted twice. Can somebody help?', 'Single user blocked'), ('Unrelated: lunch order', 'Please order pizza and drinks for our department meeting tomorrow.', 'Routine request')], 'Multilingual challenge': [('Accès VPN impossible', 'Depuis la mise à jour de Windows, je ne peux plus me connecter au VPN de mon entreprise. La connexion expire pendant l’authentification.', 'Single user blocked'), ('Error al exportar informes', 'No puedo exportar los informes de ventas a Excel después de actualizar nuestra suscripción. ¿Está incluida esta función?', 'Routine request'), ('Produktionsportal nicht erreichbar', 'Alle Kunden erhalten seit heute Morgen einen HTTP-503-Fehler. Keine Bestellung kann abgeschlossen werden.', 'Organization-wide critical outage'), ('Falha na autenticação da API', 'Nossa integração recebe HTTP 401 ao chamar a API, mesmo com um token OAuth válido e as permissões corretas.', 'Single user blocked')]}
st.markdown("""<style>
.block-container {max-width:1250px;padding-top:2rem;}
.hero {background:linear-gradient(115deg,#101b39,#183d66 60%,#087e8b);padding:30px;border-radius:22px;color:white;margin-bottom:24px;}
.hero h1 {color:white;font-size:2.5rem;margin:8px 0;} .hero p {color:#dcecff;} 
[data-testid="stMetric"] {border:1px solid #8b9bb344;border-radius:14px;padding:14px;}
[data-testid="stMetricValue"] {font-size:1.3rem;white-space:normal;overflow-wrap:anywhere;}
.stButton button {border-radius:12px;min-height:44px;}
</style>""", unsafe_allow_html=True)
st.markdown('<div class="hero"><div style="font-size:12px;letter-spacing:3px;color:#76e4df;font-weight:700">SERVICE OPERATIONS / AI TRIAGE</div><h1>IT Service Desk Copilot</h1><p>Turn incoming tickets into actionable support queues. One model. Four queues. Faster triage.</p><div style="font-size:12px;color:#bce9ef">MULTILINGUAL DISTILBERT &nbsp; • &nbsp; LIVE INFERENCE &nbsp; • &nbsp; HUMAN-IN-THE-LOOP</div></div>', unsafe_allow_html=True)
with st.sidebar:
    st.header("Operations console")
    st.caption("MODEL / Multilingual DistilBERT")
    st.caption("TASK / Queue classification")
    st.caption("REVIEW / 60% score threshold")
    st.divider()
    st.subheader("Quick test scenarios")
    st.caption("Choose a category and load a realistic ticket. Test labels are not model predictions.")
    group = st.selectbox("Scenario category", list(SCENARIOS))
    choices = SCENARIOS[group]
    title = st.selectbox("Test ticket", [x[0] for x in choices], key="scenario_"+group)
    if st.button("Load selected scenario", use_container_width=True):
        title,description,impact_value = next(x for x in choices if x[0] == title)
        st.session_state.update(ticket_subject=title,ticket_body=description,ticket_impact=impact_value)
        st.session_state.pop("triage_result",None)
    if group.startswith("Additional"):
        st.caption("Outside trained queues: the model may still predict one of its four known classes.")
    if st.button("Reset workspace", use_container_width=True):
        st.session_state.update(ticket_subject="",ticket_body="",ticket_impact="Single user blocked")
        st.session_state.pop("triage_result",None)
    st.divider()
    st.caption("Fictional tickets only. Never submit passwords or confidential information.")
left,right=st.columns([6,5],gap="large")
with left:
    with st.container(border=True):
        st.subheader("01 / Compose ticket")
        with st.form("ticket"):
            subject=st.text_input("Ticket subject",key="ticket_subject",placeholder="e.g. VPN authentication failure")
            body=st.text_area("Ticket description",key="ticket_body",height=190,placeholder="Describe the issue, error messages and affected users.")
            impact=st.radio("Reported impact",list(PRIORITIES),index=1,key="ticket_impact")
            submitted=st.form_submit_button("Analyze ticket →",type="primary",use_container_width=True)
        if submitted:
            text=(subject+"\n"+body).strip()
            st.session_state.pop("triage_result",None)
            if not text: st.error("Enter a ticket subject or description.")
            elif len(text)>12000: st.error("Please shorten the ticket to 12,000 characters.")
            else:
                with st.spinner("Analyzing ticket..."):
                    clf=load_classifier(MODEL_ID)
                    start=time.perf_counter()
                    result=clf(text,truncation=True,max_length=128)[0]
                    label,score=result["label"],float(result["score"])
                    st.session_state.triage_result=(label,score,PRIORITIES[impact],label if score>=.60 else "Manual review",(time.perf_counter()-start)*1000,subject)
with right:
    with st.container(border=True):
        st.subheader("02 / Triage intelligence")
        if "triage_result" in st.session_state:
            label,score,priority,route,elapsed,original_subject=st.session_state.triage_result
            st.caption("Last analyzed: "+(original_subject or "Untitled ticket"))
            st.metric("Predicted queue",label)
            st.metric("Model confidence",f"{score:.1%}")
            st.progress(score)
            a,b=st.columns(2)
            a.metric("Priority",priority)
            b.metric("Routing",route)
            st.caption(f"Inference latency: {elapsed:.0f} ms")
            if route=="Manual review": st.warning("Human review recommended: low model confidence.")
            else: st.info("Suggested assignment — verify before routing.")
        else:
            st.info("Ready for your next ticket. Load a scenario or enter your own description.")
        st.divider()
        st.markdown("**How it works**")
        st.caption("Ticket → Tokenizer → DistilBERT → Queue prediction")
        st.caption("Priority uses reported impact. Confidence is an uncalibrated model score, not a guarantee.")
st.divider()
st.caption("IT Service Desk Copilot · Research prototype · Multilingual ticket triage")
