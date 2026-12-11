#property copyright "XM Forex Scanner Bridge v5.0 ML-Exit"
#property version   "5.00"
#include <Trade\Trade.mqh>

CTrade trade;
int last_processed_id = 0;

int OnInit()
{
   EventSetTimer(5);
   Print("XM_Bridge_Executor v5.0 iniciado (Antifragil + Trailing ATR + Cierre ML)...");
   return(INIT_SUCCEEDED);
}

void OnDeinit(const int reason)
{
   EventKillTimer();
}

string ExtractJsonValue(string json, string key)
{
   string search = "\"" + key + "\":";
   int pos = StringFind(json, search);
   if(pos < 0) return "";
   pos += StringLen(search);
   while(pos < StringLen(json) && (StringGetCharacter(json, pos) == ' ' || StringGetCharacter(json, pos) == '\"'))
      pos++;
   int end = pos;
   while(end < StringLen(json) && StringGetCharacter(json, end) != ',' && StringGetCharacter(json, end) != '}' && StringGetCharacter(json, end) != '\"' && StringGetCharacter(json, end) != '\n' && StringGetCharacter(json, end) != '\r')
      end++;
   return StringSubstr(json, pos, end - pos);
}

string ResolveBrokerSymbol(string base_sym)
{
   string cands[4];
   cands[0] = base_sym + "micro#";
   cands[1] = base_sym + "#";
   cands[2] = base_sym + "micro";
   cands[3] = base_sym;
   for(int i = 0; i < 4; i++)
   {
      if(SymbolSelect(cands[i], true))
         return cands[i];
   }
   return "";
}

double GetCurrentATR(string sym)
{
   int handle = iATR(sym, PERIOD_H4, 14);
   if(handle == INVALID_HANDLE) return 0.0;
   double buf[];
   ArraySetAsSeries(buf, true);
   double val = 0.0;
   if(CopyBuffer(handle, 0, 1, 1, buf) > 0)
      val = buf[0];
   IndicatorRelease(handle);
   return val;
}

bool HasPyramidAlready(string sym, string base_comment)
{
   string pyr_tag = base_comment + "_PYR";
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong tk = PositionGetTicket(i);
      if(PositionSelectByTicket(tk) && PositionGetString(POSITION_SYMBOL) == sym)
      {
         if(StringFind(PositionGetString(POSITION_COMMENT), pyr_tag) >= 0)
            return true;
      }
   }
   return false;
}

void CloseByCommentPrefix(string target_comment)
{
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong tk = PositionGetTicket(i);
      if(PositionSelectByTicket(tk))
      {
         string cmt = PositionGetString(POSITION_COMMENT);
         if(StringFind(cmt, target_comment) >= 0)
         {
            if(trade.PositionClose(tk))
               Print("Cierre Anticipado IA ejecutado en XM para ticket #", tk, " (", cmt, ")");
         }
      }
   }
}

void ManagePositionsAntifragil()
{
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong ticket = PositionGetTicket(i);
      if(!PositionSelectByTicket(ticket)) continue;
      string comment = PositionGetString(POSITION_COMMENT);
      if(StringFind(comment, "XM_Scanner_") < 0) continue;

      string sym   = PositionGetString(POSITION_SYMBOL);
      long ptype   = PositionGetInteger(POSITION_TYPE);
      double open  = PositionGetDouble(POSITION_PRICE_OPEN);
      double sl    = PositionGetDouble(POSITION_SL);
      double tp    = PositionGetDouble(POSITION_TP);
      double vol   = PositionGetDouble(POSITION_VOLUME);
      int digits   = (int)SymbolInfoInteger(sym, SYMBOL_DIGITS);
      double atr   = GetCurrentATR(sym);

      if(sl <= 0 || tp <= 0) continue;

      if(ptype == POSITION_TYPE_BUY)
      {
         double bid = SymbolInfoDouble(sym, SYMBOL_BID);
         double init_risk = MathAbs(tp - open) / 2.50;
         if(init_risk > 0 && bid >= open + 1.5 * init_risk)
         {
            double new_sl = open + 0.15 * init_risk;
            if(atr > 0)
               new_sl = MathMax(new_sl, bid - 2.0 * atr);
            new_sl = NormalizeDouble(new_sl, digits);
            if(new_sl > sl + SymbolInfoDouble(sym, SYMBOL_POINT) * 10)
            {
               trade.PositionModify(ticket, new_sl, tp);
               Print("Antifragil BUY ", sym, " -> SL asegurado en ", new_sl);
            }
            if(StringFind(comment, "_PYR") < 0 && !HasPyramidAlready(sym, comment))
            {
               double pyr_lot = MathMax(0.01, NormalizeDouble(vol * 0.65, 2));
               if(trade.Buy(pyr_lot, sym, 0.0, new_sl, tp, comment + "_PYR"))
                  Print("Piramidacion Antifragil BUY activada en ", sym, " | Lote extra: ", pyr_lot);
            }
         }
      }
      else if(ptype == POSITION_TYPE_SELL)
      {
         double ask = SymbolInfoDouble(sym, SYMBOL_ASK);
         double init_risk = MathAbs(open - tp) / 2.50;
         if(init_risk > 0 && ask <= open - 1.5 * init_risk)
         {
            double new_sl = open - 0.15 * init_risk;
            if(atr > 0)
               new_sl = MathMin(new_sl, ask + 2.0 * atr);
            new_sl = NormalizeDouble(new_sl, digits);
            if(new_sl < sl - SymbolInfoDouble(sym, SYMBOL_POINT) * 10)
            {
               trade.PositionModify(ticket, new_sl, tp);
               Print("Antifragil SELL ", sym, " -> SL asegurado en ", new_sl);
            }
            if(StringFind(comment, "_PYR") < 0 && !HasPyramidAlready(sym, comment))
            {
               double pyr_lot = MathMax(0.01, NormalizeDouble(vol * 0.65, 2));
               if(trade.Sell(pyr_lot, sym, 0.0, new_sl, tp, comment + "_PYR"))
                  Print("Piramidacion Antifragil SELL activada en ", sym, " | Lote extra: ", pyr_lot);
            }
         }
      }
   }
}

void OnTimer()
{
   if(!TerminalInfoInteger(TERMINAL_TRADE_ALLOWED) || !MQLInfoInteger(MQL_TRADE_ALLOWED))
      return;

   ManagePositionsAntifragil();

   if(!FileIsExist("xm_ordenes.json", FILE_COMMON))
      return;

   int handle = FileOpen("xm_ordenes.json", FILE_READ|FILE_TXT|FILE_COMMON|FILE_ANSI);
   if(handle == INVALID_HANDLE) return;

   string content = "";
   while(!FileIsEnding(handle))
      content += FileReadString(handle) + "\n";
   FileClose(handle);

   int id = (int)StringToInteger(ExtractJsonValue(content, "id"));
   if(id <= 0 || id == last_processed_id)
      return;

   string action    = ExtractJsonValue(content, "action");
   string base_sym  = ExtractJsonValue(content, "symbol_base");
   string direction = ExtractJsonValue(content, "direction");
   double lot       = StringToDouble(ExtractJsonValue(content, "lot"));
   double sl        = StringToDouble(ExtractJsonValue(content, "sl"));
   double tp        = StringToDouble(ExtractJsonValue(content, "tp"));
   string comment   = ExtractJsonValue(content, "comment");

   if(action == "CLOSE_EARLY")
   {
      CloseByCommentPrefix(comment);
      last_processed_id = id;
      GlobalVariableSet(GVAR_ID, (double)id);
      FileDelete(InpOrderFile, FILE_COMMON);
      return;
   }

   string sym = ResolveBrokerSymbol(base_sym);
   if(sym == "")
   {
      last_processed_id = id;
      GlobalVariableSet(GVAR_ID, (double)id);
      FileDelete(InpOrderFile, FILE_COMMON);
      return;
   }

   int digits = (int)SymbolInfoInteger(sym, SYMBOL_DIGITS);
   sl = NormalizeDouble(sl, digits);
   tp = NormalizeDouble(tp, digits);

   bool ok = false;
   if(direction == "BUY")
      ok = trade.Buy(lot, sym, 0.0, sl, tp, comment);
   else if(direction == "SELL")
      ok = trade.Sell(lot, sym, 0.0, sl, tp, comment);

   if(ok)
   {
      Print("Orden ejecutada en XM: ", direction, " ", sym, " | Lote: ", lot, " | SL: ", sl, " | TP: ", tp);
      last_processed_id = id;
      GlobalVariableSet(GVAR_ID, (double)id);
      FileDelete(InpOrderFile, FILE_COMMON);
   }
}
