import asyncio
import random
from datetime import datetime
from pyrogram import Client, filters
from pyrogram.types import Message
from motor.motor_asyncio import AsyncIOMotorClient

# --- [အဆင့် ၁: API configuration ဖြည့်သွင်းခြင်း] ---
API_ID = 31091864
API_HASH = "7dba0625e71b54cf60195da146d4d465"
BOT_TOKEN = "6707490163:AAHzqjm3rbEZsObRiNaT7DMtw_i5WPo_0o" 
MONGO_URL = "mongodb+srv://Danny1air_botowner:unclesun108@cluster0.v2kluv5.mongodb.net/?appName=Cluster0"
OWNER_ID = 6765826972                 

# --- [အဆင့် ၂: ဘော့နှင့် ဒေတာဘေ့စ် စတင်ချိတ်ဆက်ခြင်း] ---
app = Client("casino_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

db_client = AsyncIOMotorClient(MONGO_URL)
db = db_client["casino_database"]
users_col = db["users"]          
groups_col = db["allowed_groups"]  


# --- [အဆင့် ၃: လုံခြုံရေး WHITELIST စနစ် (ခွင့်ပြုချက်မရှိလျှင် GP မှ ထွက်ရန်)] ---
@app.on_message(filters.new_chat_members)
async def on_join_group(client, message: Message):
    for member in message.new_chat_members:
            if member.is_self:
                        chat_id = message.chat.id
                                    added_by = message.from_user.id if message.from_user else None
                                                
                                                            if added_by == OWNER_ID:
                                                                            await groups_col.update_one({"chat_id": chat_id}, {"$set": {"allowed": True}}, upsert=True)
                                                                                            await message.reply_text("✅ အရှင်သခင်! ဘော့ကို ဒီ Group မှာ စတင်ခွင့်ပြုလိုက်ပါပြီ။")
                                                                                                        else:
                                                                                                                        is_allowed = await groups_col.find_one({"chat_id": chat_id})
                                                                                                                                        if not is_allowed:
                                                                                                                                                            await message.reply_text("❌ ขွင့်ပြုချက်မရှိပါ။ ဘော့အလိုအလျောက် ထွက်ပါမည်။")
                                                                                                                                                                                await client.leave_chat(chat_id)


                                                                                                                                                                                # --- [အဆင့် ٤: စီးပွားရေးစနစ် COMMANDS] ---

                                                                                                                                                                                # ဂိမ်းအကောင့်ဖွင့်ခြင်း Command
                                                                                                                                                                                @app.on_message(filters.command("register") & filters.group)
                                                                                                                                                                                async def register_user(client, message: Message):
                                                                                                                                                                                    if not await groups_col.find_one({"chat_id": message.chat.id}):
                                                                                                                                                                                            return

                                                                                                                                                                                                user_id = message.from_user.id
                                                                                                                                                                                                    user_name = message.from_user.first_name
                                                                                                                                                                                                        
                                                                                                                                                                                                            existing_user = await users_col.find_one({"_id": user_id})
                                                                                                                                                                                                                if existing_user:
                                                                                                                                                                                                                        await message.reply_text(f"⚠️ {user_name} မှာ အကောင့်ရှိပြီးသားပါ။")
                                                                                                                                                                                                                                return
                                                                                                                                                                                                                                    
                                                                                                                                                                                                                                        new_user = {
                                                                                                                                                                                                                                                "_id": user_id,
                                                                                                                                                                                                                                                        "name": user_name,
                                                                                                                                                                                                                                                                "coins": 1000,
                                                                                                                                                                                                                                                                        "daily_timestamp": 0
                                                                                                                                                                                                                                                                            }
                                                                                                                                                                                                                                                                                await users_col.insert_one(new_user)
                                                                                                                                                                                                                                                                                    await message.reply_text(f"🎉 အကောင့်ဖွင့်ခြင်း အောင်မြင်ပါတယ်။ လက်ဆောင် Coins 1,000 ထည့်ပေးလိုက်ပါပြီ။")


                                                                                                                                                                                                                                                                                    # ပိုက်ဆံစစ်ခြင်း Command
                                                                                                                                                                                                                                                                                    @app.on_message(filters.command(["bal", "balance"]) & filters.group)
                                                                                                                                                                                                                                                                                    async def check_balance(client, message: Message):
                                                                                                                                                                                                                                                                                        if not await groups_col.find_one({"chat_id": message.chat.id}):
                                                                                                                                                                                                                                                                                                return

                                                                                                                                                                                                                                                                                                    user_id = message.from_user.id
                                                                                                                                                                                                                                                                                                        user_data = await users_col.find_one({"_id": user_id})
                                                                                                                                                                                                                                                                                                            
                                                                                                                                                                                                                                                                                                                if not user_data:import
                                                                                                                                                                                                                                                                                                                        await message.reply_text("❌ မင်းမှာ အကောင့်မရှိသေးပါ။ အရင်ဆုံး `/register` လုပ်ပါ။")
                                                                                                                                                                                                                                                                                                                                return
                                                                                                                                                                                                                                                                                                                                    
                                                                                                                                                                                                                                                                                                                                        current_coins = user_data["coins"]
                                                                                                                                                                                                                                                                                                                                            await message.reply_text(f"💰 **{user_data['name']}** ရဲ့ လက်ရှိအကြွေစေ့: **{current_coins:,} Coins** ရှိပါတယ်။")


                                                                                                                                                                                                                                                                                                                                            # ဘော့စတင်ပွင့်စေခြင်း
                                                                                                                                                                                                                                                                                                                                            if __name__ == "__main__":
                                                                                                                                                                                                                                                                                                                                                print("Casino Bot စတင်ပွင့်ပါပြီ...")
                                                                                                                                                                                                                                                                                                                                                    app.run()