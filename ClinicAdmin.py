{\rtf1\ansi\ansicpg1252\cocoartf2818
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 from telegram import Update\
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes\
\
TOKEN = "7762816938:AAE0mPq9PpWFx2e5HEkBQC4ngLlzjKMR6vg"\
\
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):\
    await update.message.reply_text("\uc0\u55357 \u56395  Hello! Welcome to Dr. Smart Clinic. How can I help you today?")\
\
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):\
    await update.message.reply_text("You can ask about our working hours, doctors, or book an appointment!")\
\
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):\
    text = update.message.text.lower()\
\
    if "time" in text or "hour" in text:\
        await update.message.reply_text("\uc0\u55357 \u56656  We\'92re open from 9 AM to 6 PM, Saturday to Thursday.")\
    elif "doctor" in text:\
        await update.message.reply_text("\uc0\u55357 \u56424 \u8205 \u9877 \u65039  Dr. Reza Hosseini (General Practitioner) is available all week.")\
    elif "location" in text:\
        await update.message.reply_text("\uc0\u55357 \u56525  We\'92re located at Mashhad, Imam Reza Street, No. 45.")\
    elif "book" in text or "appointment" in text:\
        await update.message.reply_text("\uc0\u55357 \u56517  Please provide your full name and preferred time for booking.")\
    else:\
        await update.message.reply_text("I\'92m not sure, but I can help with our hours, doctor info, or booking!")\
\
app = ApplicationBuilder().token(TOKEN).build()\
\
app.add_handler(CommandHandler("start", start))\
app.add_handler(CommandHandler("help", help_command))\
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))\
\
app.run_polling()\
}
