from flask_restful import Api,Resource,reqparse
from .models import *

api = Api()

#For Campaigns
camp_parser = reqparse.RequestParser()

camp_parser.add_argument("spon_id")
camp_parser.add_argument("name")
camp_parser.add_argument("description")
camp_parser.add_argument("start_date")
camp_parser.add_argument("last_updated_dt")
camp_parser.add_argument("end_date")
camp_parser.add_argument("budget")
camp_parser.add_argument("visibility")
camp_parser.add_argument("flagged_status")
camp_parser.add_argument("goal")

#For Sponsor
spon_parser = reqparse.RequestParser()

spon_parser.add_argument("email")
spon_parser.add_argument("full_name")
spon_parser.add_argument("user_name")
spon_parser.add_argument("company_name")
spon_parser.add_argument("industry")
spon_parser.add_argument("budget")
spon_parser.add_argument("pwd")

#For Influencer
infl_parser = reqparse.RequestParser()

infl_parser.add_argument("email")
infl_parser.add_argument("full_name")
infl_parser.add_argument("user_name")
infl_parser.add_argument("platform")
infl_parser.add_argument("followers")
infl_parser.add_argument("niche")
infl_parser.add_argument("description")
infl_parser.add_argument("pwd")




class CampaignApi(Resource):

    def get(self,spon_id):
        campaigns = Campaigns.query.filter_by(spon_id=spon_id).all()

        spon_campaigns = []
        for campaign in campaigns:
            campaign_details = {}

            campaign_details["id"] = campaign.id
            campaign_details["spon_id"] = campaign.spon_id
            campaign_details["name"] = campaign.name
            campaign_details["description"] = campaign.description
            campaign_details["start_date"] = campaign.start_date
            campaign_details["last_updated_dt"] = campaign.last_updated_dt
            campaign_details["end_date"] = campaign.end_date
            campaign_details["budget"] = campaign.budget
            campaign_details["visibility"] = campaign.visibility
            campaign_details["flagged_status"] = campaign.flagged_status
            campaign_details["goal"] = campaign.goal

            spon_campaigns.append(campaign_details)
        return spon_campaigns


    def post(self,spon_id):
        camp_data = camp_parser.parse_args()
        new_campaigns = Campaigns(spon_id=spon_id, name=camp_data["name"], description=camp_data["description"], start_date=camp_data["start_date"], last_updated_dt=camp_data["last_updated_dt"], end_date=camp_data["end_date"], budget=camp_data["budget"], visibility=camp_data["visibility"], flagged_status=camp_data["flagged_status"], goal=camp_data["goal"])
        db.session.add(new_campaigns)
        db.session.commit()
        return "Campaign Created Succesfully!",201
    

    def put(self,id):
        camp_data = camp_parser.parse_args()
        campaign = Campaigns.query.filter_by(id=id).first()
        if campaign:
            campaign.spon_id = camp_data["spon_id"]
            campaign.name = camp_data["name"]         
            campaign.description = camp_data["description"]
            campaign.start_date = camp_data["start_date"]
            campaign.last_updated_dt = camp_data["last_updated_dt"]
            campaign.end_date = camp_data["end_date"]
            campaign.budget = camp_data["budget"]
            campaign.visibility = camp_data["visibility"]
            campaign.flagged_status = camp_data["flagged_status"]
            campaign.goal = camp_data["goal"]
            db.session.commit()
            return "Campaign Updated Succesfully!",200
        else:
            return "Campaign not Found!",400
        

    def delete(self,id):
        campaign = Campaigns.query.filter_by(id=id).first()
        if campaign:
            db.session.delete(campaign)
            db.session.commit()
            return "Campaign Deleted Succesfully!",200
        else:
            return "Campaign not Found!",400


class SponsorApi(Resource):

    def get(self, id):
        sponsors = Spon_Info.query.filter_by(id=id).all()

        spon_list = []
        for spon in sponsors:
            spon_details = {}
            spon_details["email"] = spon.email
            spon_details["full_name"] = spon.full_name
            spon_details["user_name"] = spon.user_name
            spon_details["company_name"] = spon.company_name
            spon_details["industry"] = spon.industry
            spon_details["budget"] = spon.budget
            spon_details["pwd"] = spon.pwd
            spon_list.append(spon_details)
        return spon_list

    def post(self):
        spon_data = spon_parser.parse_args()
        new_sponsor = Spon_Info(email=spon_data["email"], full_name=spon_data["full_name"], user_name=spon_data["user_name"], company_name=spon_data["company_name"], industry=spon_data["industry"], budget=spon_data["budget"], pwd=spon_data["pwd"])
        db.session.add(new_sponsor)
        db.session.commit()
        return "Sponsor Created Successfully!", 201
    

class InfluencerApi(Resource):

    def get(self, id):
        influencers = Infl_Info.query.filter_by(id=id).all()

        infl_list = []
        for infl in influencers:
            infl_details = {}
            infl_details["email"] = infl.email
            infl_details["full_name"] = infl.full_name
            infl_details["user_name"] = infl.user_name
            infl_details["platform"] = infl.platform
            infl_details["followers"] = infl.followers
            infl_details["niche"] = infl.niche
            infl_details["description"] = infl.description
            infl_details["pwd"] = infl.pwd
            infl_list.append(infl_details)
        return infl_list

    def post(self):
        infl_data = infl_parser.parse_args()
        new_influencer = Infl_Info(email=infl_data["email"], full_name=infl_data["full_name"], user_name=infl_data["user_name"], platform=infl_data["platform"], followers=infl_data["followers"], niche=infl_data["niche"], description=infl_data["description"], pwd=infl_data["pwd"])
        db.session.add(new_influencer)
        db.session.commit()
        return "Influencer Created Successfully!", 201


    
api.add_resource(CampaignApi,"/api/campaign/<int:spon_id>","/api/campaign/update/<int:id>","/api/campaign/delete/<int:id>")
api.add_resource(SponsorApi, "/api/sponsor", "/api/sponsor/<int:id>")
api.add_resource(InfluencerApi, "/api/influencer", "/api/influencer/<int:id>")


