from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy() 

#Admin info
class Admin_Info(db.Model):
    __tablename__ = "admin_info"
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String, nullable=False)
    full_name = db.Column(db.String, nullable=False)
    user_name = db.Column(db.String, unique=True, nullable=False)
    pwd = db.Column(db.String, nullable=False)  

#Influencer info
class Infl_Info(db.Model):
    __tablename__ = "infl_info"
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String, nullable=False)
    full_name = db.Column(db.String, nullable=False)
    user_name = db.Column(db.String, unique=True, nullable=False)
    platform = db.Column(db.String, nullable=False)
    followers = db.Column(db.Integer, nullable=False)
    niche = db.Column(db.String, nullable=False)
    description = db.Column(db.String, nullable=False)
    pwd = db.Column(db.String, nullable=False)  
    add_requests = db.relationship("Add_Request",cascade="all,delete", backref="infl_info")

#Sponsor info
class Spon_Info(db.Model):
    __tablename__ = "spon_info"
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String, nullable=False)
    full_name = db.Column(db.String, nullable=False)
    user_name = db.Column(db.String, unique=True, nullable=False)
    company_name = db.Column(db.String, nullable=False) 
    industry = db.Column(db.String, nullable=False)
    budget = db.Column(db.Integer, nullable=False)
    pwd = db.Column(db.String, nullable=False) 
    campaigns = db.relationship("Campaigns",cascade="all,delete", backref="spon_info")

#Campaigns
class Campaigns(db.Model):
    __tablename__ = "campaigns"
    id = db.Column(db.Integer, primary_key=True)
    spon_id = db.Column(db.Integer, db.ForeignKey("spon_info.id"), nullable=False)
    name = db.Column(db.String, nullable=False)
    description = db.Column(db.String, nullable=False)
    start_date = db.Column(db.String, nullable=False)
    last_updated_dt = db.Column(db.String, nullable=False)
    end_date = db.Column(db.String, nullable=False)
    budget = db.Column(db.Integer, nullable=False)
    visibility = db.Column(db.Integer, nullable=False, default=0) #Default value 0 means Public campaign, if made private value is changed to 1
    flagged_status = db.Column(db.Integer, nullable=False, default=0) #Default value 0 means Unflagged campaign, if flagged value is changed to 1
    goal = db.Column(db.String, nullable=False)
    add_requests = db.relationship("Add_Request",cascade="all,delete", backref="campaigns")

#Ad Requests
class Add_Request(db.Model):
    __tablename__ = "add_request"
    id = db.Column(db.Integer, primary_key=True)
    camp_id = db.Column(db.Integer, db.ForeignKey("campaigns.id"), nullable=False)
    infl_id = db.Column(db.Integer, db.ForeignKey("infl_info.id"), nullable=True)
    message = db.Column(db.String, nullable=False)
    requirements = db.Column(db.String, nullable=False)
    payment_amount = db.Column(db.Integer, nullable=False)
    status = db.Column(db.Integer, nullable=False, default=0) #Default value 0 means pending ad-request, if accepted value is changed to 1, if negotiated by sponsor value is changed to 2, if rejected value is changed to 3, if negotiated by influencer value is changed to 4




