#################################increase cost of oil refinery after the deployment of decarbonization technologies
#CCS retrofitting
mydata1 = read.csv('D:/refinery cost/CCS retrofitting scenario.csv', sep=",", header=TRUE, na.strings = "")
mydata2 = read.csv('D:/refinery cost/CEPCI.csv', sep=",", header=TRUE, na.strings = "")
mydata1[which(is.na(as.numeric(mydata1$Total.Capital.Expenditure..US..mil.))),]$Total.Capital.Expenditure..US..mil.=0
mydata1 <- mydata1[mydata1$Total.Capital.Expenditure..US..mil. != 0, ]
mydata3 = merge(mydata1,mydata2,by.x = "Start.Year",by.y = "年份", all.x = TRUE)
k=1
CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,177]*365*10^6)
CAPEX[which(is.na(CAPEX))]=0
CAPEX[which(is.infinite(CAPEX))]=0
OPEXmin = CAPEX*0.481081081081081
OPEXmax = CAPEX*0.536363636363636
OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Energyefficiency[which(is.na(Energyefficiency))]=0
Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biocrude[which(is.na(Biocrude))]=0
PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biomassgasification[which(is.na(Biomassgasification))]=0
SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
SPV[which(is.na(SPV))]=0
originalcost = CAPEX+OPEX+mydata3[,3043+k]
costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
  Biomassgasification+SPV
totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
Year = rep(2021, 1062)
Refinery = mydata3$Refinery
newdata = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                     PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                     costaftermitigation, totaloriginalcost, totalcostaftermitigation)
head(newdata)
for(k in 2:50){
  CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,(176+k)]*365*10^6)
  CAPEX[which(is.na(CAPEX))]=0
  CAPEX[which(is.infinite(CAPEX))]=0
  OPEXmin = CAPEX*0.481081081081081
  OPEXmax = CAPEX*0.536363636363636
  OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
  Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Energyefficiency[which(is.na(Energyefficiency))]=0
  Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biocrude[which(is.na(Biocrude))]=0
  PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
  OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
  PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
  OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
  ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
  Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biomassgasification[which(is.na(Biomassgasification))]=0
  SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  SPV[which(is.na(SPV))]=0
  originalcost = CAPEX+OPEX+mydata3[,3043+k]
  costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
    Biomassgasification+SPV
  totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
  totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
  Year = rep(2020+k, 1062)
  Refinery = mydata3$Refinery
  newdata1 = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                        PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                        costaftermitigation, totaloriginalcost, totalcostaftermitigation)
  newdata = rbind(newdata,newdata1)
}
head(newdata)
成本 = aggregate(newdata[,c(14:15)],by=list(Refinery = newdata$Refinery),FUN=sum, na.rm = T)
write.csv(成本, "D:/refinery cost/increase proportion of oil refinery cost for CCS retrofitting scenario.csv")
write.csv(newdata, "D:/refinery cost/increase of oil refinery cost for CCS retrofitting scenario.csv")



#CCS and clean hydrogen
mydata1 = read.csv('D:/refinery cost/CCS and clean hydrogen scenario.csv', sep=",", header=TRUE, na.strings = "")
mydata2 = read.csv('D:/refinery cost/CEPCI.csv', sep=",", header=TRUE, na.strings = "")
mydata1[which(is.na(as.numeric(mydata1$Total.Capital.Expenditure..US..mil.))),]$Total.Capital.Expenditure..US..mil.=0
mydata1 <- mydata1[mydata1$Total.Capital.Expenditure..US..mil. != 0, ]
mydata3 = merge(mydata1,mydata2,by.x = "Start.Year",by.y = "年份", all.x = TRUE)
k=1
CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,177]*365*10^6)
CAPEX[which(is.na(CAPEX))]=0
CAPEX[which(is.infinite(CAPEX))]=0
OPEXmin = CAPEX*0.481081081081081
OPEXmax = CAPEX*0.536363636363636
OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Energyefficiency[which(is.na(Energyefficiency))]=0
Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biocrude[which(is.na(Biocrude))]=0
PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biomassgasification[which(is.na(Biomassgasification))]=0
SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
SPV[which(is.na(SPV))]=0
originalcost = CAPEX+OPEX+mydata3[,3043+k]
costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
  Biomassgasification+SPV
totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
Year = rep(2021, 1062)
Refinery = mydata3$Refinery
newdata = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                     PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                     costaftermitigation, totaloriginalcost, totalcostaftermitigation)
head(newdata)
for(k in 2:50){
  CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,(176+k)]*365*10^6)
  CAPEX[which(is.na(CAPEX))]=0
  CAPEX[which(is.infinite(CAPEX))]=0
  OPEXmin = CAPEX*0.481081081081081
  OPEXmax = CAPEX*0.536363636363636
  OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
  Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Energyefficiency[which(is.na(Energyefficiency))]=0
  Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biocrude[which(is.na(Biocrude))]=0
  PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
  OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
  PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
  OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
  ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
  Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biomassgasification[which(is.na(Biomassgasification))]=0
  SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  SPV[which(is.na(SPV))]=0
  originalcost = CAPEX+OPEX+mydata3[,3043+k]
  costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
    Biomassgasification+SPV
  totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
  totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
  Year = rep(2020+k, 1062)
  Refinery = mydata3$Refinery
  newdata1 = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                        PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                        costaftermitigation, totaloriginalcost, totalcostaftermitigation)
  newdata = rbind(newdata,newdata1)
}
head(newdata[,c(14:15)])
成本 = aggregate(newdata[,c(14:15)],by=list(Refinery = newdata$Refinery),FUN=sum, na.rm = T)
write.csv(成本, "D:/refinery cost/increase proportion of oil refinery cost for CCS and clean hydrogen scenario.csv")
write.csv(newdata, "D:/refinery cost/increase of oil refinery cost for CCS and clean hydrogen scenario.csv")




#Bio-refinery
mydata1 = read.csv('D:/refinery cost/bio-refinery scenario.csv', sep=",", header=TRUE, na.strings = "")
mydata2 = read.csv('D:/refinery cost/CEPCI.csv', sep=",", header=TRUE, na.strings = "")
mydata1[which(is.na(as.numeric(mydata1$Total.Capital.Expenditure..US..mil.))),]$Total.Capital.Expenditure..US..mil.=0
mydata1 <- mydata1[mydata1$Total.Capital.Expenditure..US..mil. != 0, ]
mydata3 = merge(mydata1,mydata2,by.x = "Start.Year",by.y = "年份", all.x = TRUE)
k=1
CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,177]*365*10^6)
CAPEX[which(is.na(CAPEX))]=0
CAPEX[which(is.infinite(CAPEX))]=0
OPEXmin = CAPEX*0.481081081081081
OPEXmax = CAPEX*0.536363636363636
OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Energyefficiency[which(is.na(Energyefficiency))]=0
Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biocrude[which(is.na(Biocrude))]=0
PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biomassgasification[which(is.na(Biomassgasification))]=0
SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
SPV[which(is.na(SPV))]=0
originalcost = CAPEX+OPEX+mydata3[,3043+k]
costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
  Biomassgasification+SPV
totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
Year = rep(2021, 1062)
Refinery = mydata3$Refinery
newdata = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                     PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                     costaftermitigation, totaloriginalcost, totalcostaftermitigation)
head(newdata)
for(k in 2:50){
  CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,(176+k)]*365*10^6)
  CAPEX[which(is.na(CAPEX))]=0
  CAPEX[which(is.infinite(CAPEX))]=0
  OPEXmin = CAPEX*0.481081081081081
  OPEXmax = CAPEX*0.536363636363636
  OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
  Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Energyefficiency[which(is.na(Energyefficiency))]=0
  Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biocrude[which(is.na(Biocrude))]=0
  PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
  OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
  PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
  OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
  ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
  Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biomassgasification[which(is.na(Biomassgasification))]=0
  SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  SPV[which(is.na(SPV))]=0
  originalcost = CAPEX+OPEX+mydata3[,3043+k]
  costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
    Biomassgasification+SPV
  totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
  totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
  Year = rep(2020+k, 1062)
  Refinery = mydata3$Refinery
  newdata1 = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                        PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                        costaftermitigation, totaloriginalcost, totalcostaftermitigation)
  newdata = rbind(newdata,newdata1)
}
head(newdata[,c(14:15)])
成本 = aggregate(newdata[,c(14:15)],by=list(Refinery = newdata$Refinery),FUN=sum, na.rm = T)
write.csv(成本, "D:/refinery cost/increase proportion of oil refinery cost for bio-refinery scenario.csv")
write.csv(newdata, "D:/refinery cost/increase of oil refinery cost for bio-refinery scenario.csv")




#Accelerated deployment
mydata1 = read.csv('D:/refinery cost/ealynewresultCCShydrogen.csv', sep=",", header=TRUE, na.strings = "")
mydata2 = read.csv('D:/refinery cost/CEPCI.csv', sep=",", header=TRUE, na.strings = "")
mydata1[which(is.na(as.numeric(mydata1$Total.Capital.Expenditure..US..mil.))),]$Total.Capital.Expenditure..US..mil.=0
mydata1 <- mydata1[mydata1$Total.Capital.Expenditure..US..mil. != 0, ]
mydata3 = merge(mydata1,mydata2,by.x = "Start.Year",by.y = "年份", all.x = TRUE)
k=1
CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,177]*365*10^6)
CAPEX[which(is.na(CAPEX))]=0
CAPEX[which(is.infinite(CAPEX))]=0
OPEXmin = CAPEX*0.481081081081081
OPEXmax = CAPEX*0.536363636363636
OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Energyefficiency[which(is.na(Energyefficiency))]=0
Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biocrude[which(is.na(Biocrude))]=0
PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biomassgasification[which(is.na(Biomassgasification))]=0
SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
SPV[which(is.na(SPV))]=0
originalcost = CAPEX+OPEX+mydata3[,3043+k]
costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
  Biomassgasification+SPV
totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
Year = rep(2021, 1062)
Refinery = mydata3$Refinery
newdata = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                     PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                     costaftermitigation, totaloriginalcost, totalcostaftermitigation)
head(newdata)
for(k in 2:50){
  CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,(176+k)]*365*10^6)
  CAPEX[which(is.na(CAPEX))]=0
  CAPEX[which(is.infinite(CAPEX))]=0
  OPEXmin = CAPEX*0.481081081081081
  OPEXmax = CAPEX*0.536363636363636
  OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
  Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Energyefficiency[which(is.na(Energyefficiency))]=0
  Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biocrude[which(is.na(Biocrude))]=0
  PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
  OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
  PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
  OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
  ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
  Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biomassgasification[which(is.na(Biomassgasification))]=0
  SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  SPV[which(is.na(SPV))]=0
  originalcost = CAPEX+OPEX+mydata3[,3043+k]
  costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
    Biomassgasification+SPV
  totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
  totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
  Year = rep(2020+k, 1062)
  Refinery = mydata3$Refinery
  newdata1 = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                        PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                        costaftermitigation, totaloriginalcost, totalcostaftermitigation)
  newdata = rbind(newdata,newdata1)
}
head(newdata[,c(14:15)])
成本 = aggregate(newdata[,c(14:15)],by=list(Refinery = newdata$Refinery),FUN=sum, na.rm = T)
write.csv(成本, "D:/refinery cost/increase proportion of oil refinery cost for ealynewresultCCShydrogen.csv")
write.csv(newdata, "D:/refinery cost/increase of oil refinery cost for ealynewresultCCShydrogen.csv")



#Acclerated deployment with bio-refinery
mydata1 = read.csv('D:/refinery cost/newresultearlybiorefinery.csv', sep=",", header=TRUE, na.strings = "")
mydata2 = read.csv('D:/refinery cost/CEPCI.csv', sep=",", header=TRUE, na.strings = "")
mydata1[which(is.na(as.numeric(mydata1$Total.Capital.Expenditure..US..mil.))),]$Total.Capital.Expenditure..US..mil.=0
mydata1 <- mydata1[mydata1$Total.Capital.Expenditure..US..mil. != 0, ]
mydata3 = merge(mydata1,mydata2,by.x = "Start.Year",by.y = "年份", all.x = TRUE)
k=1
CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,177]*365*10^6)
CAPEX[which(is.na(CAPEX))]=0
CAPEX[which(is.infinite(CAPEX))]=0
OPEXmin = CAPEX*0.481081081081081
OPEXmax = CAPEX*0.536363636363636
OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Energyefficiency[which(is.na(Energyefficiency))]=0
Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biocrude[which(is.na(Biocrude))]=0
PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
Biomassgasification[which(is.na(Biomassgasification))]=0
SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
SPV[which(is.na(SPV))]=0
originalcost = CAPEX+OPEX+mydata3[,3043+k]
costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
  Biomassgasification+SPV
totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
Year = rep(2021, 1062)
Refinery = mydata3$Refinery
newdata = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                     PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                     costaftermitigation, totaloriginalcost, totalcostaftermitigation)
head(newdata)
for(k in 2:50){
  CAPEX = as.numeric(mydata3$Total.Capital.Expenditure..US..mil.)*10^6/mydata3$指数*mydata2[which(mydata2$年份==2020),2]*0.1*1.1^mydata3$退役年份/(1.1^mydata3$退役年份-1)/(mydata3[,(176+k)]*365*10^6)
  CAPEX[which(is.na(CAPEX))]=0
  CAPEX[which(is.infinite(CAPEX))]=0
  OPEXmin = CAPEX*0.481081081081081
  OPEXmax = CAPEX*0.536363636363636
  OPEX = CAPEX*(0.481081081081081+0.536363636363636)/2
  Energyefficiency = mydata3[,2126-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Energyefficiency[which(is.na(Energyefficiency))]=0
  Biocrude = mydata3[,2177-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biocrude[which(is.na(Biocrude))]=0
  PostcombustionCCSatfurnacesandboilers = mydata3[,2228-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatfurnacesandboilers[which(is.na(PostcombustionCCSatfurnacesandboilers))]=0
  OxycombustionCCSatfurnacesandboilers = mydata3[,2279-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatfurnacesandboilers[which(is.na(OxycombustionCCSatfurnacesandboilers))]=0
  PostcombustionCCSatFCC = mydata3[,2330-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  PostcombustionCCSatFCC[which(is.na(PostcombustionCCSatFCC))]=0
  OxycombustionCCSatFCC = mydata3[,2381-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  OxycombustionCCSatFCC[which(is.na(OxycombustionCCSatFCC))]=0
  ESMRwithpostcombustionCCS = mydata3[,2432-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  ESMRwithpostcombustionCCS[which(is.na(ESMRwithpostcombustionCCS))]=0
  Biomassgasification = mydata3[,2483-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  Biomassgasification[which(is.na(Biomassgasification))]=0
  SPV = mydata3[,2534-1+k]*365/1000*10^9/(mydata3[,176+k]*365*10^6)
  SPV[which(is.na(SPV))]=0
  originalcost = CAPEX+OPEX+mydata3[,3043+k]
  costaftermitigation = originalcost+Energyefficiency+Biocrude+PostcombustionCCSatfurnacesandboilers+OxycombustionCCSatfurnacesandboilers+PostcombustionCCSatFCC+OxycombustionCCSatFCC+ESMRwithpostcombustionCCS+
    Biomassgasification+SPV
  totaloriginalcost=originalcost*mydata3[,176+k]*365*10^6/10^9
  totalcostaftermitigation=costaftermitigation*mydata3[,176+k]*365*10^6/10^9
  Year = rep(2020+k, 1062)
  Refinery = mydata3$Refinery
  newdata1 = data.frame(Refinery, Year, Energyefficiency, Biocrude, PostcombustionCCSatfurnacesandboilers, OxycombustionCCSatfurnacesandboilers,
                        PostcombustionCCSatFCC, OxycombustionCCSatFCC, ESMRwithpostcombustionCCS, Biomassgasification, SPV, originalcost,
                        costaftermitigation, totaloriginalcost, totalcostaftermitigation)
  newdata = rbind(newdata,newdata1)
}
head(newdata[,c(14:15)])
成本 = aggregate(newdata[,c(14:15)],by=list(Refinery = newdata$Refinery),FUN=sum, na.rm = T)
write.csv(成本, "D:/refinery cost/increase proportion of oil refinery cost for newresultearlybiorefinery.csv")
write.csv(newdata, "D:/refinery cost/increase of oil refinery cost for newresultearlybiorefinery.csv")





mydata1 = read.csv('D:/refinery cost/increase of oil refinery cost for newresultCCShydrogen.csv', sep=",", header=TRUE, na.strings = "")
head(mydata1)
mydata1[which(mydata1$Variation==0),15]="NA"
mydata1[which(mydata1$Variation==0),16]="NA"
newdata = data.frame(mydata1[1:1062,2],mydata1[1:1062,3])
for (i in 1:50) {
  newdata = data.frame(newdata,mydata1[(1+1062*(i-1)):(1062+1062*(i-1)),15])
}
newdata1 = data.frame(mydata1[1:1062,2],mydata1[1:1062,3])
for (i in 1:50) {
  newdata1 = data.frame(newdata1,mydata1[(1+1062*(i-1)):(1062+1062*(i-1)),16])
}
write.csv(newdata, "D:/refinery cost/newresultCCShydrogenincreasecostbyrefinery1.csv")
write.csv(newdata1, "D:/refinery cost/newresultCCShydrogenincreasecostbyrefinery2.csv")

mydata1 = read.csv('D:/refinery cost/increase of oil refinery cost for ealynewresultCCShydrogen.csv', sep=",", header=TRUE, na.strings = "")
head(mydata1)
mydata1[which(mydata1$Variation==0),15]="NA"
mydata1[which(mydata1$Variation==0),16]="NA"
newdata = data.frame(mydata1[1:1062,2],mydata1[1:1062,3])
for (i in 1:50) {
  newdata = data.frame(newdata,mydata1[(1+1062*(i-1)):(1062+1062*(i-1)),15])
}
newdata1 = data.frame(mydata1[1:1062,2],mydata1[1:1062,3])
for (i in 1:50) {
  newdata1 = data.frame(newdata1,mydata1[(1+1062*(i-1)):(1062+1062*(i-1)),16])
}
write.csv(newdata, "D:/refinery cost/ealynewresultCCShydrogenincreasecostbyrefinery1.csv")
write.csv(newdata1, "D:/refinery cost/ealynewresultCCShydrogenincreasecostbyrefinery2.csv")

mydata1 = read.csv('D:/refinery cost/increase of oil refinery cost for newresultbiorefinery.csv', sep=",", header=TRUE, na.strings = "")
head(mydata1)
mydata1[which(mydata1$Variation==0),15]="NA"
mydata1[which(mydata1$Variation==0),16]="NA"
newdata = data.frame(mydata1[1:1062,2],mydata1[1:1062,3])
for (i in 1:50) {
  newdata = data.frame(newdata,mydata1[(1+1062*(i-1)):(1062+1062*(i-1)),15])
}
newdata1 = data.frame(mydata1[1:1062,2],mydata1[1:1062,3])
for (i in 1:50) {
  newdata1 = data.frame(newdata1,mydata1[(1+1062*(i-1)):(1062+1062*(i-1)),16])
}
write.csv(newdata, "D:/refinery cost/newresultbiorefineryincreasecostbyrefinery1.csv")
write.csv(newdata1, "D:/refinery cost/newresultbiorefineryincreasecostbyrefinery2.csv")

mydata1 = read.csv('D:/refinery cost/increase of oil refinery cost for newresultearlybiorefinery.csv', sep=",", header=TRUE, na.strings = "")
head(mydata1)
mydata1[which(mydata1$Variation==0),15]="NA"
mydata1[which(mydata1$Variation==0),16]="NA"
newdata = data.frame(mydata1[1:1062,2],mydata1[1:1062,3])
head(newdata)
for (i in 1:50) {
  newdata = data.frame(newdata,mydata1[(1+1062*(i-1)):(1062+1062*(i-1)),15])
}
newdata1 = data.frame(mydata1[1:1062,2],mydata1[1:1062,3])
for (i in 1:50) {
  newdata1 = data.frame(newdata1,mydata1[(1+1062*(i-1)):(1062+1062*(i-1)),16])
}
write.csv(newdata, "D:/refinery cost/newresultearlybiorefineryincreasecostbyrefinery1.csv")
write.csv(newdata1, "D:/refinery cost/newresultearlybiorefineryincreasecostbyrefinery2.csv")