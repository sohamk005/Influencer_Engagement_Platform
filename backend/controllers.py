from flask import Flask, render_template, request
from backend.models import *
from flask import current_app as app
from app import app, db
import datetime

@app.route("/")
def home_login():
    return render_template("home/home_login.html")

@app.route("/home_signup")
def home_signup():
    return render_template("home/home_signup.html")

@app.route('/logout')
def logout():
    return render_template("home/home_login.html")

#Admin login ( This Opens the Admin Profile Page after succesfull login)
@app.route("/admin_login",methods=["GET","POST"])
def admin_login():
    if request.method == "POST":
        uname = request.form.get("uname")
        pwd = request.form.get("pwd")
        usr = Admin_Info.query.filter_by(user_name=uname, pwd=pwd).first()
        if usr:
            campaign_summary = fetch_campaigns()
            admin_info = usr
            adds_summary = fetch_add_requests()
            infl_summary = fetch_influencers()
            spon_summary = fetch_sponsors()
            flagged_campaigns = fetch_flagged_campaigns()
            

            return render_template("admin/admin_dashboard_profile.html", username=uname, admin_info=admin_info, admin_id=admin_info.id, campaigns=campaign_summary, add_search_result=adds_summary, infl_summary=infl_summary, spon_summary=spon_summary, flagged_campaigns=flagged_campaigns)
        else:
            return render_template("admin/admin_login.html",msg = "Invalid Credentials!!")
    return render_template("admin/admin_login.html")

#Influencer login ( This Opens the Influencer Profile Page after succesfull login)
@app.route("/infl_login",methods=["GET","POST"])
def infl_login():
    if request.method == "POST":
        uname = request.form.get("uname")
        pwd = request.form.get("pwd")
        usr = Infl_Info.query.filter_by(user_name=uname, pwd=pwd).first()
        if usr:
            infl_info = fetch_influencer_info(usr.id)
            pending_add_summary = fetch_pending_addrequests(usr.id)
            accepted_add_summary = fetch_accepted_addrequests(usr.id)
            return render_template("influencer/infl_dashboard_profile.html", username=infl_info.user_name, infl_info=infl_info, infl_id=infl_info.id,  pendingadrequests=pending_add_summary, acceptedadrequests=accepted_add_summary)
        else:
            return render_template("influencer/infl_login.html",msg = "Invalid Credentials!!")
    return render_template("influencer/infl_login.html")

#Sponsor login
@app.route("/spon_login",methods=["GET","POST"])
def spon_login():
    if request.method == "POST":
        uname = request.form.get("uname")
        pwd = request.form.get("pwd")
        usr = Spon_Info.query.filter_by(user_name=uname, pwd=pwd).first()
        if usr:
            spon_info=fetch_sponsor_info(usr.id)
            pending_adds = fetch_pending_add_requests(usr.id)
            accepted_adds = fetch_accepted_add_requests(usr.id)
            negotiated_adds = fetch_negotiated_add_requests(usr.id)
            rejected_adds = fetch_rejected_add_requests(usr.id)
            return render_template('sponsor/spon_dashboard_profile.html', id=spon_info.id, name=spon_info.user_name, campaigns=spon_info.campaigns, spon_info=spon_info, pending_adds=pending_adds, accepted_adds=accepted_adds, negotiated_adds=negotiated_adds, rejected_adds=rejected_adds)
        else:
            return render_template("sponsor/spon_login.html",msg = "Invalid Credentials!!")
    return render_template("sponsor/spon_login.html")


#Admin Signin 
@app.route("/admin_signup", methods=["GET","POST"])
def admin_signup():
    if request.method == "POST":
        email = request.form.get("email")
        uname = request.form.get("uname")
        fname = request.form.get("fname")
        pwd = request.form.get("pwd")
        seccode = request.form.get("seccode")
        #Using a Security code to authenticate Admin

        usr = Admin_Info.query.filter_by(user_name=uname).first()
        if (not usr and seccode == "THIS_IS_ADMIN"):
            newuser = Admin_Info(email=email, user_name=uname, full_name=fname, pwd=pwd)
            db.session.add(newuser)
            db.session.commit()
            return render_template("admin/admin_login.html", msg="Registered Succesfully! Login with your Credentials.")
        
        else:
            if (usr):
                return render_template("admin/admin_signup.html", msg="User Already Exists!!")
            else:
                return render_template("admin/admin_signup.html", msg="Invalid Security Code!!")
        
    return render_template("admin/admin_signup.html")


#Influencer Signin 
@app.route("/infl_signup", methods=["GET","POST"])
def infl_signup():
    if request.method == "POST":
        email = request.form.get("email")
        uname = request.form.get("uname")
        fname = request.form.get("fname")
        plat = request.form.get("plat")
        follower = request.form.get("follower")
        niche = request.form.get("niche")
        descrip = request.form.get("descrip")
        pwd = request.form.get("pwd")

        usr = Infl_Info.query.filter_by(user_name=uname).first()
        if (not usr):
            newuser = Infl_Info(email=email, user_name=uname, full_name=fname, platform=plat, niche=niche, followers=follower, description=descrip, pwd=pwd)
            db.session.add(newuser)
            db.session.commit()
            return render_template("influencer/infl_login.html", msg="Registered Succesfully! Login with your Credentials.")
        
        else:
            return render_template("influencer/infl_signup.html", msg="User Already Exists!!")
        
    return render_template("influencer/infl_signup.html")

#Sponsor Signin 
@app.route("/spon_signup", methods=["GET","POST"])
def spon_signup():
    if request.method == "POST":
        email = request.form.get("email")
        uname = request.form.get("uname")
        fname = request.form.get("fname")
        compname = request.form.get("compname")
        industry = request.form.get("industry")
        budget = request.form.get("budget")
        pwd = request.form.get("pwd")

        usr = Spon_Info.query.filter_by(user_name=uname).first()
        if (not usr):
            newuser = Spon_Info(email=email, user_name=uname, full_name=fname, company_name=compname, industry=industry, budget=budget, pwd=pwd)
            db.session.add(newuser)
            db.session.commit()
            return render_template("sponsor/spon_login.html", msg="Registered Succesfully! Login with your Credentials.")
        
        else:
            return render_template("sponsor/spon_signup.html", msg="User Already Exists!!")
        
    return render_template("sponsor/spon_signup.html")

#Admin Profile page
@app.route("/admin/admin_dashboard_profile/<int:id>")
def admin_dashboard_profile(id):
    admin_info = fetch_admin_info(id)
    campaign_summary = fetch_campaigns()
    adds_summary = fetch_add_requests()
    infl_summary = fetch_influencers()
    spon_summary = fetch_sponsors()
    flagged_campaigns = fetch_flagged_campaigns()
    return render_template("admin/admin_dashboard_profile.html", username=admin_info.user_name, admin_info=admin_info, admin_id=admin_info.id, campaigns=campaign_summary, add_search_result=adds_summary, infl_summary=infl_summary, spon_summary=spon_summary, flagged_campaigns=flagged_campaigns)

#Influencer Profile page
@app.route("/influencer/infl_dashboard_profile/<int:id>")
def infl_dashboard_profile(id):
    infl_info = fetch_influencer_info(id)
    pending_add_summary = fetch_pending_addrequests(id)
    accepted_add_summary = fetch_accepted_addrequests(id)
    
    
    return render_template("influencer/infl_dashboard_profile.html", username=infl_info.user_name, infl_info=infl_info, infl_id=infl_info.id, pendingadrequests=pending_add_summary, acceptedadrequests=accepted_add_summary)

#Influencer Find page
@app.route("/influencer/infl_dashboard_find/<int:id>")
def infl_dashboard_find(id):
    infl_info = fetch_influencer_info(id)
    pending_add_summary = fetch_pending_addrequests(id)
    accepted_add_summary = fetch_accepted_addrequests(id)
    
    return render_template("influencer/infl_dashboard_find.html", username=infl_info.user_name, infl_info=infl_info, infl_id=infl_info.id, pendingadrequests=pending_add_summary, acceptedadrequests=accepted_add_summary)


#Sponsor Campaigns page
@app.route("/sponsor/spon_dashboard_campaign/<int:id>")
def sponsor_dashboard_campaign(id):
    spon_info=fetch_sponsor_info(id)
    return render_template('sponsor/spon_dashboard_campaign.html', id=spon_info.id, name=spon_info.user_name, campaigns=spon_info.campaigns, spon_info=spon_info)

#Sponsor Profile page
@app.route("/sponsor/spon_dashboard_profile/<int:id>")
def sponsor_dashboard_profile(id):
    spon_info=fetch_sponsor_info(id)

    pending_adds = fetch_pending_add_requests(id)
    accepted_adds = fetch_accepted_add_requests(id)
    negotiated_adds = fetch_negotiated_add_requests(id)
    rejected_adds = fetch_rejected_add_requests(id)
    return render_template('sponsor/spon_dashboard_profile.html', id=spon_info.id, name=spon_info.user_name, campaigns=spon_info.campaigns, spon_info=spon_info, pending_adds=pending_adds, accepted_adds=accepted_adds, negotiated_adds=negotiated_adds, rejected_adds=rejected_adds)

#Sponsor Find page
@app.route("/sponsor/spon_dashboard_find/<int:id>")
def sponsor_dashboard_find(id):
    spon_info=fetch_sponsor_info(id)
    ad_requests = get_sponsor_ad_requests(id)
    return render_template('sponsor/spon_dashboard_find.html', ad_requests=ad_requests, id=spon_info.id, name=spon_info.user_name, campaigns=spon_info.campaigns, spon_info=spon_info)

@app.route("/influencer/edit/<int:id>", methods=["GET", "POST"])
def edit_influencer(id):
    
    if request.method == "POST":
        new_platform = request.form.get("platform")
        new_followers = request.form.get("followers")
        new_niche = request.form.get("niche")
        new_description = request.form.get("description")
        influencer = Infl_Info.query.filter_by(id=id).first()
        
        influencer.platform = new_platform
        influencer.followers = new_followers
        influencer.niche = new_niche
        influencer.description = new_description

        db.session.commit()
        infl_info = fetch_influencer_info(id)
        pending_add_summary = fetch_pending_addrequests(id)
        accepted_add_summary = fetch_accepted_addrequests(id)

        return render_template("influencer/infl_dashboard_profile.html", username=infl_info.user_name, infl_info=infl_info, infl_id=infl_info.id, pendingadrequests=pending_add_summary, acceptedadrequests=accepted_add_summary)
    
    

#Sponsor creates new campaigns using this
@app.route("/campaign/add/<int:id>", methods=["GET","POST"])  
def new_campaigns(id):
    if request.method == "POST":
        spon_id=id
        name = request.form.get("name")
        description = request.form.get("description")
        start_date = str(datetime.date.today().strftime("%d/%m/%Y")) #dd/mm/yyyy
        last_updated_dt = str(datetime.date.today().strftime("%d/%m/%Y")) #dd/mm/yyyy
        end_date = request.form.get("end_date")
        budget = request.form.get("budget")
        visibility = request.form.get("visibility")
        flagged_status=0
        goal=request.form.get("goal")
        camp_obj = Campaigns(spon_id=spon_id, name=name, description=description, start_date=start_date, last_updated_dt=last_updated_dt, end_date=end_date, budget=budget, visibility=visibility, flagged_status=flagged_status, goal=goal)
        db.session.add(camp_obj)
        db.session.commit()
        spon_info=fetch_sponsor_info(id)
        return render_template("sponsor/spon_dashboard_campaign.html",id=spon_info.id, name=spon_info.user_name, campaigns=spon_info.campaigns)

#Edit Campaigns by Sponsor
@app.route("/campaign/edit/<int:id>", methods=["GET", "POST"])
def edit_campaign(id):
    if request.method == "POST":
        camp_id=request.form.get("camp_id")
        new_name = request.form.get("name")
        new_description = request.form.get("description")
        new_end_date = request.form.get("end_date")
        new_budget = request.form.get("budget")
        new_visibility = request.form.get("visibility")
        new_goal = request.form.get("goal")
        new_last_updated_dt = str(datetime.date.today().strftime("%d/%m/%Y")) # Update the last_updated_dt to today
        
        camp_obj = Campaigns.query.filter_by(id=camp_id, name=new_name).first()
        camp_obj.name=new_name
        camp_obj.description=new_description
        camp_obj.end_date=new_end_date
        camp_obj.budget=new_budget
        if new_visibility:
            camp_obj.visibility=new_visibility
        else:
            camp_obj.visibility=0
        camp_obj.goal=new_goal
        camp_obj.last_updated_dt=new_last_updated_dt
        db.session.commit()
        spon_info = fetch_sponsor_info(id)
        return render_template("sponsor/spon_dashboard_campaign.html", id=spon_info.id, name=spon_info.user_name, campaigns=spon_info.campaigns)


#Delete Campaigns by Sponsor
@app.route("/campaign/delete/<int:id>", methods=["GET","POST"])  
def delete_campaign(id):
    if request.method == "POST":
        camp_id=request.form.get("camp_id")
        name = request.form.get("name")
        camp_obj=Campaigns.query.filter_by(id=camp_id, name=name).first()
        db.session.delete(camp_obj)
        db.session.commit()
        spon_info = fetch_sponsor_info(id)
        return render_template("sponsor/spon_dashboard_campaign.html",id=spon_info.id, name=spon_info.user_name, campaigns=spon_info.campaigns)


#Sponsor can create Ad-requests using this
@app.route("/adrequest/add/<int:id>",methods=["GET","POST"])
def add_ad(id):
    if request.method=="POST":
        camp_id = request.form.get("camp_id")
        message = request.form.get("message")
        requirements = request.form.get("requirements")
        payment_amount = request.form.get("payment_amount")
        status=request.form.get("status")
        ad=Add_Request(camp_id=camp_id, message=message, requirements=requirements, payment_amount=payment_amount, status=status)
        db.session.add(ad)
        db.session.commit()
        spon_info=fetch_sponsor_info(id)
        return render_template("sponsor/spon_dashboard_campaign.html",id=spon_info.id,name=spon_info.user_name,campaigns=spon_info.campaigns)

#Edit Add-request
@app.route("/adrequest/edit/<int:id>",methods=["GET","POST"])
def edit_ad(id):
    if request.method=="POST":
        add_id = request.form.get("add_id")
        new_message = request.form.get("message")
        new_requirements = request.form.get("requirements")
        new_payment_amount = request.form.get("payment_amount")
        new_status=request.form.get("status") #True or false
        ad_obj=Add_Request.query.filter_by(id=add_id).first()
        ad_obj.message=new_message
        ad_obj.requirements=new_requirements
        ad_obj.payment_amount=new_payment_amount
        if new_status:
            ad_obj.status=new_status
        else:
            ad_obj.status=0

        db.session.commit()
        spon_info=fetch_sponsor_info(id)
        return render_template("sponsor/spon_dashboard_campaign.html",id=spon_info.id, name=spon_info.user_name, campaigns=spon_info.campaigns)

#Delete Ad-Request
@app.route("/adrequest/delete/<int:id>",methods=["GET","POST"])
def delete_ad(id):
    if request.method=="POST":
        add_id = request.form.get("add_id")
        message = request.form.get("message") 
        ad_obj = Add_Request.query.filter_by(id=add_id, message=message).first()
        db.session.delete(ad_obj)
        db.session.commit()
        spon_info=fetch_sponsor_info(id)
        return render_template("sponsor/spon_dashboard_campaign.html",id=spon_info.id,name=spon_info.user_name, campaigns=spon_info.campaigns)


#Delete By Admin (Admin can deletes Campaigns from Admin profile )
@app.route("/admin/campaign/delete/<int:admin_id>", methods=["GET","POST"])  
def delete_campaign_admin(admin_id):
    if request.method == "POST":
        camp_id=request.form.get("camp_id")
        #spon_id=request.form.get("spon_id")
        name = request.form.get("name")
        camp_obj=Campaigns.query.filter_by(id=camp_id, name=name).first()
        db.session.delete(camp_obj)
        db.session.commit()
        admin_info = fetch_admin_info(admin_id)
        campaign_summary = fetch_campaigns()
        adds_summary = fetch_add_requests()
        infl_summary = fetch_influencers()
        spon_summary = fetch_sponsors()
        flagged_campaigns = fetch_flagged_campaigns()
        return render_template("admin/admin_dashboard_profile.html", username=admin_info.user_name, admin_info=admin_info, admin_id=admin_info.id, campaigns=campaign_summary, add_search_result=adds_summary, infl_summary=infl_summary, spon_summary=spon_summary, flagged_campaigns=flagged_campaigns)


#Search - Influencers (Sponsors can search Influencers)
@app.route("/search/influencers/<int:id>", methods=["GET", "POST"])
def Influencers_search(id):
    influencers = request.form.get("infl_search")
    filter_criteria = request.form.get("filter_criteria")
    infl_search_result = []
    spon_info=fetch_sponsor_info(id)
    ad_requests = get_sponsor_ad_requests(id)

    if influencers and filter_criteria:
        search_pattern = f"%{influencers}%"
        
        if filter_criteria == "id":
            infl_search_result = Infl_Info.query.filter(Infl_Info.id.like(search_pattern)).all()
        elif filter_criteria == "user_name":
            infl_search_result = Infl_Info.query.filter(Infl_Info.user_name.like(search_pattern)).all()
        elif filter_criteria == "platform":
            infl_search_result = Infl_Info.query.filter(Infl_Info.platform.like(search_pattern)).all()
        elif filter_criteria == "followers":
            infl_search_result = Infl_Info.query.filter(Infl_Info.followers.like(search_pattern)).all()
        elif filter_criteria == "niche":
            infl_search_result = Infl_Info.query.filter(Infl_Info.niche.like(search_pattern)).all()

    return render_template("sponsor/spon_dashboard_find.html", infl_search_result=infl_search_result, ad_requests=ad_requests, id=spon_info.id, name=spon_info.user_name, campaigns=spon_info.campaigns, spon_info=spon_info)


#Send Add request by Sponsor (Sponsor can send requests to a Influencer )
@app.route("/adrequest/sendrequest/<int:id>",methods=["GET","POST"])
def send_ad_request_spon(id):
    if request.method=="POST":
        add_id = request.form.get("add_id")
        infl_id = request.form.get("infl_id")

        ad_obj=Add_Request.query.filter_by(id=add_id).first()
        ad_obj.infl_id=infl_id
    
        db.session.commit()
        spon_info=fetch_sponsor_info(id)
        return render_template("sponsor/spon_dashboard_find.html",id=spon_info.id, name=spon_info.user_name, campaigns=spon_info.campaigns)

#Search - Campaigns (Influencers can seacrch for campaigns)
@app.route("/search/campaigns/<int:id>", methods=["GET", "POST"])
def Campaigns_search(id):
    campaigns = request.form.get("camp_search")
    filter_criteria = request.form.get("filter_criteria")
    camp_search_result = []
    infl_info = fetch_influencer_info(id)
    camp_requests = fetch_campaigns()

    if filter_criteria == "all":
        camp_search_result = Campaigns.query.filter_by(visibility=0).all()
    elif campaigns and filter_criteria:
        search_pattern = f"%{campaigns}%"
        
        if filter_criteria == "id":
            camp_search_result = Campaigns.query.filter(Campaigns.id.like(search_pattern)).all()
        elif filter_criteria == "name":
            camp_search_result = Campaigns.query.filter(Campaigns.name.like(search_pattern)).all()
        elif filter_criteria == "budget":
            camp_search_result = Campaigns.query.filter(Campaigns.budget.like(search_pattern)).all()
        elif filter_criteria == "goal":
            camp_search_result = Campaigns.query.filter(Campaigns.goal.like(search_pattern)).all()

    return render_template("influencer/infl_dashboard_find.html", camp_search_result=camp_search_result, camp_requests=camp_requests, id=infl_info.id, name=infl_info.user_name, infl_info=infl_info)
    

# Search Add Requests (Influencers can seacrch for Ad-requests)
@app.route("/search/add_requests/<int:id>", methods=["GET", "POST"])
def Add_Requests_search(id):
    add_requests = request.form.get("add_search")
    filter_criteria = request.form.get("filter_criteria")
    add_search_result = []
    infl_info = fetch_influencer_info(id)
    ad_requests = fetch_add_requests()  

    if filter_criteria == "all":
        add_search_result = Add_Request.query.all()
    elif add_requests and filter_criteria:
        search_pattern = f"%{add_requests}%"

        if filter_criteria == "id":
            add_search_result = Add_Request.query.filter(Add_Request.id.like(search_pattern)).all()
        elif filter_criteria == "camp_id":
            add_search_result = Add_Request.query.filter(Add_Request.camp_id.like(search_pattern)).all()
        elif filter_criteria == "requirements":
            add_search_result = Add_Request.query.filter(Add_Request.requirements.like(search_pattern)).all()
        elif filter_criteria == "message":
            add_search_result = Add_Request.query.filter(Add_Request.message.like(search_pattern)).all()
        elif filter_criteria == "payment_amount":
            add_search_result = Add_Request.query.filter(Add_Request.payment_amount.like(search_pattern)).all()

    return render_template("influencer/infl_dashboard_find.html", add_search_result=add_search_result, ad_requests=ad_requests, id=infl_info.id, name=infl_info.user_name, infl_info=infl_info)

#Send Add request by Influencer (Influencer can send Ad-request to a sponsor)
@app.route("/influencer/adrequest/sendrequest/<int:id>",methods=["GET","POST"])
def send_ad_request_infl(id):
    if request.method=="POST":
        add_id = request.form.get("add_id")
        camp_id = request.form.get("camp_id")

        ad_obj=Add_Request.query.filter_by(id=add_id).first()
        ad_obj.infl_id=id
    
        db.session.commit()
        infl_info=fetch_influencer_info(id)
        return render_template("influencer/infl_dashboard_find.html", id=infl_info.id, name=infl_info.user_name, infl_info=infl_info)


#Accept Ad-request by Influencer from Profile (Accepting request sent by a Sponsor)
@app.route("/influencer/adrequest/acceptrequest/<int:id>",methods=["GET","POST"])
def accept_ad_request_infl(id):
    if request.method=="POST":
        infl_id = request.form.get("infl_id")
        new_message = request.form.get("message")

        ad_obj = Add_Request.query.filter_by(infl_id=infl_id, message=new_message).first()
        ad_obj.status = 1
    
        db.session.commit()
        infl_info = fetch_influencer_info(id)
        pending_add_summary = fetch_pending_addrequests(id)
        accepted_add_summary = fetch_accepted_addrequests(id)
        return render_template("influencer/infl_dashboard_profile.html", username=infl_info.user_name, infl_info=infl_info, infl_id=infl_info.id,  pendingadrequests=pending_add_summary, acceptedadrequests=accepted_add_summary)


#Accept Ad-request by Sponsor from Profile (Accepting request sent by a Influencer)
@app.route("/sponsor/adrequest/acceptrequest/<int:id>",methods=["GET","POST"])
def accept_ad_request_spon(id):
    if request.method=="POST":
        infl_id = request.form.get("infl_id")
        new_message = request.form.get("message")

        ad_obj = Add_Request.query.filter_by(infl_id=infl_id, message=new_message).first()
        ad_obj.status = 1
    
        db.session.commit()
        spon_info = fetch_sponsor_info(id)
        
        pending_adds = fetch_pending_add_requests(id)
        accepted_adds = fetch_accepted_add_requests(id)
        negotiated_adds = fetch_negotiated_add_requests(id)
        rejected_adds = fetch_rejected_add_requests(id)
        return render_template('sponsor/spon_dashboard_profile.html', id=spon_info.id, name=spon_info.user_name, campaigns=spon_info.campaigns, spon_info=spon_info, pending_adds=pending_adds, accepted_adds=accepted_adds, negotiated_adds=negotiated_adds, rejected_adds=rejected_adds)
       

#Negotiate Ad-request by Influencer from Profile (Influencer can send a negotiated request by changing Payment_amount)
@app.route("/influencer/adrequest/negotiaterequest/<int:id>",methods=["GET","POST"])
def negotiate_ad_request_infl(id):
    if request.method=="POST":
        infl_id = request.form.get("infl_id")
        new_message = request.form.get("message")
        new_payment = request.form.get("payment_amount")

        ad_obj = Add_Request.query.filter_by(infl_id=infl_id, message=new_message).first()
        ad_obj.payment_amount = new_payment
        ad_obj.status = 4
    
        db.session.commit()
        infl_info = fetch_influencer_info(id)
        pending_add_summary = fetch_pending_addrequests(id)
        accepted_add_summary = fetch_accepted_addrequests(id)
        return render_template("influencer/infl_dashboard_profile.html", username=infl_info.user_name, infl_info=infl_info, infl_id=infl_info.id,  pendingadrequests=pending_add_summary, acceptedadrequests=accepted_add_summary)


#Negotiate Ad-request by Sponsor from Profile (Sponsor can send a negotiated request by changind Payment_amount)
@app.route("/sponsor/adrequest/negotiaterequest/<int:id>",methods=["GET","POST"])
def negotiate_ad_request_spon(id):
    if request.method=="POST":
        infl_id = request.form.get("infl_id")
        new_message = request.form.get("message")
        new_payment = request.form.get("payment_amount")

        ad_obj = Add_Request.query.filter_by(infl_id=infl_id, message=new_message).first()
        ad_obj.payment_amount = new_payment
        ad_obj.status = 2
    
        db.session.commit()
        spon_info = fetch_sponsor_info(id)
        
        pending_adds = fetch_pending_add_requests(id)
        accepted_adds = fetch_accepted_add_requests(id)
        negotiated_adds = fetch_negotiated_add_requests(id)
        rejected_adds = fetch_rejected_add_requests(id)
        return render_template('sponsor/spon_dashboard_profile.html', id=spon_info.id, name=spon_info.user_name, campaigns=spon_info.campaigns, spon_info=spon_info, pending_adds=pending_adds, accepted_adds=accepted_adds, negotiated_adds=negotiated_adds, rejected_adds=rejected_adds)


#Delete Ad-request by Influencer from Profile (here Influencer can reject a ad-request sent by sponsor )
@app.route("/influencer/adrequest/delete/<int:id>",methods=["GET","POST"])
def delete_ad_request_infl(id):
    if request.method=="POST":
        infl_id = request.form.get("infl_id")
        new_message = request.form.get("message")

        ad_obj = Add_Request.query.filter_by(infl_id=infl_id, message=new_message).first()
        ad_obj.status = 3
    
        db.session.commit()
        infl_info = fetch_influencer_info(id)
        pending_add_summary = fetch_pending_addrequests(id)
        accepted_add_summary = fetch_accepted_addrequests(id)
        return render_template("influencer/infl_dashboard_profile.html", username=infl_info.user_name, infl_info=infl_info, infl_id=infl_info.id,  pendingadrequests=pending_add_summary, acceptedadrequests=accepted_add_summary)


#Delete Ad-request by Sponsor from Profile (Sponsor can reject a ad-request sent by a Influencer)
@app.route("/sponsor/adrequest/delete/<int:id>",methods=["GET","POST"])
def delete_ad_request_sponsor(id):
    if request.method=="POST":
        infl_id = request.form.get("infl_id")
        new_message = request.form.get("message")

        ad_obj = Add_Request.query.filter_by(infl_id=infl_id, message=new_message).first()
        ad_obj.status = 3
    
        db.session.commit()
        spon_info = fetch_sponsor_info(id)
        
        pending_adds = fetch_pending_add_requests(id)
        accepted_adds = fetch_accepted_add_requests(id)
        negotiated_adds = fetch_negotiated_add_requests(id)
        rejected_adds = fetch_rejected_add_requests(id)
        return render_template('sponsor/spon_dashboard_profile.html', id=spon_info.id, name=spon_info.user_name, campaigns=spon_info.campaigns, spon_info=spon_info, pending_adds=pending_adds, accepted_adds=accepted_adds, negotiated_adds=negotiated_adds, rejected_adds=rejected_adds)


#Flag a Campaign by Influencer (Influencer can Flag a Campaign as Inappropraite)
@app.route("/campaign/flag/<int:id>",methods=["GET","POST"])
def flag_campaign(id):
    if request.method=="POST":
        spon_id = request.form.get("spon_id")
        camp_id = request.form.get("camp_id")

        camp_obj=Campaigns.query.filter_by(id=camp_id, spon_id=spon_id).first()
        camp_obj.flagged_status = 1
    
        db.session.commit()
        infl_info=fetch_influencer_info(id)
        return render_template("influencer/infl_dashboard_find.html", id=infl_info.id, name=infl_info.user_name, infl_info=infl_info)
    
#Flag a Campaign by Admin (Admin can see all flagged campaigns and can delete the flagged campaigns)
@app.route("/admin/campaign/flag/<int:id>",methods=["GET","POST"])
def flag_campaign_admin(id):
    if request.method=="POST":
        spon_id = request.form.get("spon_id")
        camp_id = request.form.get("camp_id")

        camp_obj=Campaigns.query.filter_by(id=camp_id, spon_id=spon_id).first()
        camp_obj.flagged_status = 1
    
        db.session.commit()
        admin_info = fetch_admin_info(id)
        campaign_summary = fetch_campaigns()
        adds_summary = fetch_add_requests()
        infl_summary = fetch_influencers()
        spon_summary = fetch_sponsors()
        flagged_campaigns = fetch_flagged_campaigns()
        return render_template("admin/admin_dashboard_profile.html", username=admin_info.user_name, admin_info=admin_info, admin_id=admin_info.id, campaigns=campaign_summary, add_search_result=adds_summary, infl_summary=infl_summary, spon_summary=spon_summary, flagged_campaigns=flagged_campaigns)

#UnFlag a Campaign by Admin (Admin can see all flagged campaigns and can unflag the flagged campaigns)
@app.route("/campaign/unflag/<int:id>",methods=["GET","POST"])
def Unflag_campaign(id):
    if request.method=="POST":
        spon_id = request.form.get("spon_id")
        camp_id = request.form.get("camp_id")

        camp_obj=Campaigns.query.filter_by(id=camp_id, spon_id=spon_id).first()
        camp_obj.flagged_status = 0
    
        db.session.commit()
        admin_info = fetch_admin_info(id)
        campaign_summary = fetch_campaigns()
        adds_summary = fetch_add_requests()
        infl_summary = fetch_influencers()
        spon_summary = fetch_sponsors()
        flagged_campaigns = fetch_flagged_campaigns()
        return render_template("admin/admin_dashboard_profile.html", username=admin_info.user_name, admin_info=admin_info, admin_id=admin_info.id, campaigns=campaign_summary, add_search_result=adds_summary, infl_summary=infl_summary, spon_summary=spon_summary, flagged_campaigns=flagged_campaigns)

#these are the necessary functions for various operations and functioning of project-->     

def fetch_campaigns(): 
    campaigns=Campaigns.query.filter_by(flagged_status=0).all()
    campaign_list={}
    for campaign in campaigns:
        if campaign.id  not in campaign_list.keys():
            campaign_list[campaign.id] = [campaign.user_name, len(campaign.lists)]

    return campaign_list


def get_sponsor_ad_requests(id):
    ad_requests = db.session.query(Add_Request).\
        join(Campaigns, Add_Request.camp_id == Campaigns.id).\
        join(Spon_Info, Campaigns.spon_id == Spon_Info.id).\
        filter(Spon_Info.id == id and Campaigns.id == Add_Request.camp_id).\
        all()
    return ad_requests
    

def fetch_flagged_campaigns():
    campaigns=Campaigns.query.filter_by(flagged_status=1).all()
    campaign_list={}
    for campaign in campaigns:
        if campaign.id  not in campaign_list.keys():
            campaign_list[campaign.id] = [campaign.name, len(campaign.add_requests)]

    return campaign_list

def fetch_admin_info(id):
    admin_info=Admin_Info.query.filter_by(id=id).first()
    return admin_info

def fetch_influencer_info(id):
    influencer_info=Infl_Info.query.filter_by(id=id).first()
    return influencer_info

def fetch_sponsor_info(id):
    sponsor_info=Spon_Info.query.filter_by(id=id).first()
    return sponsor_info

def fetch_sponsors():
    sponsors = Spon_Info.query.all()
    sponsor_list = {}
    for sponsor in sponsors:
        if sponsor.id  not in sponsor_list.keys():
            sponsor_list[sponsor.id] = [sponsor.email, sponsor.full_name, sponsor.user_name, sponsor.company_name, sponsor.industry, sponsor.budget, len(sponsor.campaigns)]
    return sponsor_list

def fetch_influencers():
    influencers = Infl_Info.query.all()
    influencer_list = {}
    for influencer in influencers:
        if influencer.id  not in influencer_list.keys():
            influencer_list[influencer.id] = [influencer.email, influencer.full_name, influencer.user_name, influencer.platform, influencer.followers, influencer.niche, influencer.description, len(influencer.add_requests)]
    return influencer_list

def fetch_campaigns():
    campaigns = Campaigns.query.all()
    campaign_list = {}
    for campaign in campaigns:
        if campaign.id  not in campaign_list.keys():
            campaign_list[campaign.id] = [campaign.spon_id, campaign.name, campaign.description, campaign.start_date, campaign.last_updated_dt, campaign.end_date, campaign.budget, campaign.visibility, campaign.flagged_status, campaign.goal, len(campaign.add_requests)]
    return campaign_list

def fetch_add_requests():
    add_requests = Add_Request.query.all()
    add_request_list = {}
    for add_request in add_requests:
        if add_request.id not in add_request_list.keys():
            add_request_list[add_request.id] = [add_request.camp_id, add_request.requirements,add_request.message,add_request.payment_amount]
    return add_request_list


def fetch_pending_addrequests(id):
    adrequests = Add_Request.query.filter(Add_Request.infl_id == id, Add_Request.status.in_([0, 2])).all()
    adds_list = {}
    for add in adrequests:

        if add.id  not in adds_list.keys():
            adds_list[add.id] = [add.camp_id, add.infl_id, add.message, add.requirements, add.payment_amount]

    return adds_list

def fetch_accepted_addrequests(id):
    adrequests = Add_Request.query.filter_by(infl_id=id, status=1).all()
    adds_list = {}
    for add in adrequests:

        if add.id  not in adds_list.keys():
            adds_list[add.id] = [add.camp_id, add.message, add.requirements, add.payment_amount]

    return adds_list

def fetch_negotiated_add_requests(addlist):
    add_ids = addlist
    add_requests = Add_Request.query.filter_by(status=2).all()
    add_request_list = {}
    for add_request in add_requests:
        if add_request.id not in add_request_list.keys() and add_request.id in add_ids:
            add_request_list[add_request.id] = [add_request.camp_id, add_request.requirements,add_request.message,add_request.payment_amount]
    return add_request_list

def fetch_pending_add_requests(id):
    pending_adds = (
        db.session.query(Add_Request).join(Campaigns, Campaigns.id == Add_Request.camp_id).filter(Campaigns.spon_id == id, Add_Request.status == 0).all()
    )
    return pending_adds

def fetch_accepted_add_requests(id):
    accepted_adds = (
        db.session.query(Add_Request)
        .join(Campaigns, Campaigns.id == Add_Request.camp_id)
        .filter(Campaigns.spon_id == id, Add_Request.status == 1)
        .all()
    )
    return accepted_adds

def fetch_negotiated_add_requests(id):
    negotiated_adds = (
        db.session.query(Add_Request)
        .join(Campaigns, Campaigns.id == Add_Request.camp_id)
        .filter(Campaigns.spon_id == id, Add_Request.status == 4)
        .all()
    )
    return negotiated_adds

def fetch_rejected_add_requests(id):
    rejected_adds = (
        db.session.query(Add_Request)
        .join(Campaigns, Campaigns.id == Add_Request.camp_id)
        .filter(Campaigns.spon_id == id, Add_Request.status == 3)
        .all()
    )
    return rejected_adds

#-------------------------End of Project Controllers -------------------------------------------------------------------------------------------