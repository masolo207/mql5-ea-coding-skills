// Illustrative native script, not a trading EA. Compile/run in MetaEditor/MT5.
// Replace the simple pure predicate with a shared production .mqh function.
#property strict
int total=0;
int failures=0;
bool CrossUp(const double before,const double after,const double level)
{
   return before<=level && after>level;
}
void Check(const bool expected,const bool actual,const string id)
{
   total++;
   if(expected!=actual)
   {
      failures++;
      PrintFormat("FAIL id=%s expected=%d actual=%d",id,(int)expected,(int)actual);
   }
}
void OnStart()
{
   Check(true,CrossUp(99,101,100),"cross");
   Check(true,CrossUp(100,101,100),"equal-before");
   Check(false,CrossUp(99,100,100),"touch-only");
   Check(false,CrossUp(101,102,100),"already-above");
   Check(false,CrossUp(101,99,100),"wrong-direction");
   PrintFormat("TEST_SUMMARY total=%d failures=%d",total,failures);
}
