#################################mitigation cost and mitigation potential of oil refinery after the deployment of decarbonization technologies
#CCS retrofitting
mydata = read.csv('D:/refinery cost/CCS retrofitting scenario.csv', sep=",", header=TRUE, na.strings = "")
mydata=as.data.frame(lapply(mydata, function(x) gsub("NA", 0, x)))
数据集 = data.frame(mydata[,177:226],as.numeric(mydata$Furnace.and.boilers)+as.numeric(mydata$Hydrogen.production)+as.numeric(mydata$FCC..kg.bbl.),
                 mydata[,239:288],mydata[,340:390],mydata[,2125:2583],mydata[,2584:3042])
 
# Convert all columns in the entire dataframe to numeric type
数据集 <- as.data.frame(lapply(数据集, function(x) as.numeric(as.character(x))))
数据集1 = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,mydata$退役次序,
                  数据集[,1:50]*数据集[,51]*365/1000,
                  数据集[,52:101]*365/1000,数据集[,102:152]*365/1000,数据集[,153:611]*365/1000,数据集[,612:1070]*365/1000,mydata$Refinery)
row_sums原始排放量 <- apply(数据集1[, 5:54], 1, sum)
row_sums减排后排放量 <- apply(数据集1[, 55:104], 1, sum)
减排量 <- row_sums原始排放量-row_sums减排后排放量
newresultCCS = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,row_sums原始排放量,row_sums减排后排放量,减排量)
newdata4 = aggregate(newresultCCS[,c(4:6)],by=list(Country = newresultCCS$mydata.Country),FUN=sum, na.rm = T)
newdata5 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
newdata6 = aggregate(数据集1[,c(105:155)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
newdata7 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
write.csv(newdata7, "D:/refinery cost/emissions reduction by country by type CCS retrofitting scenario.csv")
write.csv(newdata6, "D:/refinery cost/emissions cost by country by type CCS retrofitting scenario.csv")
write.csv(newdata4, "D:/refinery cost/emissions emissions by country CCS retrofitting scenario.csv")
write.csv(newdata5, "D:/refinery cost/emissions emissions by region CCS retrofitting scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/emissions cost by region CCS retrofitting scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/emissions cost by refinery configuration CCS retrofitting scenario.csv")
技术 = c("original carbon emissions","carbon emissions","total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost","energyefficiencypotential","bio.crudepotential","postcombustionatutilitiespotential","oxycombustionatutilitiespotential","postcombustionatFCCpotential","oxycombustionatFCCpotential",
       "ESMRpostcombustionatSMRpotential","biomassgasificationpotential","PVpotential")
 
newdata = data.frame(数据集1$mydata.Refinery,rep(技术[1],1062),rep(0,1062),数据集1[,5:54])
colnames(newdata)<-c('炼油厂','类别',as.character(2020:2070))
 
data = data.frame(数据集1$mydata.Refinery,rep(技术[2],1062),rep(0,1062),数据集1[,55:104])
colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
newdata = rbind(newdata,data)
for(i in 3:21){
  data = data.frame(数据集1$mydata.Refinery,rep(技术[i],1062),数据集1[,(105+51*(i-3)):(155+51*(i-3))])
  colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/emissions reduction and economic cost by refinery CCS retrofitting scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis, Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,newdata5$Type, rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
colnames(newdata)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,newdata5$Type,rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
  colnames(data)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic cost by region by configuration type CCS retrofitting scenario.csv")

#CCS and clean hydrogen
mydata = read.csv('D:/refinery cost/CCS and clean hydrogen scenario.csv', sep=",", header=TRUE, na.strings = "")
mydata=as.data.frame(lapply(mydata, function(x) gsub("NA", 0, x)))
数据集 = data.frame(mydata[,177:226],as.numeric(mydata$Furnace.and.boilers)+as.numeric(mydata$Hydrogen.production)+as.numeric(mydata$FCC..kg.bbl.),
                 mydata[,239:288],mydata[,340:390],mydata[,2125:2583],mydata[,2584:3042])
 
# Convert all columns in the entire dataframe to numeric type
数据集 <- as.data.frame(lapply(数据集, function(x) as.numeric(as.character(x))))
数据集1 = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,mydata$退役次序,
                  数据集[,1:50]*数据集[,51]*365/1000,
                  数据集[,52:101]*365/1000,数据集[,102:152]*365/1000,数据集[,153:611]*365/1000,数据集[,612:1070]*365/1000,mydata$Refinery)
row_sums原始排放量 <- apply(数据集1[, 5:54], 1, sum)
row_sums减排后排放量 <- apply(数据集1[, 55:104], 1, sum)
减排量 <- row_sums原始排放量-row_sums减排后排放量
newresultCCS = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,row_sums原始排放量,row_sums减排后排放量,减排量)
newdata4 = aggregate(newresultCCS[,c(4:6)],by=list(Country = newresultCCS$mydata.Country),FUN=sum, na.rm = T)
newdata5 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
newdata6 = aggregate(数据集1[,c(105:155)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
newdata7 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
write.csv(newdata7, "D:/refinery cost/emissions reduction by country by type CCS and clean hydrogen scenario.csv")
write.csv(newdata6, "D:/refinery cost/economic cost by country by type CCS and clean hydrogen scenario.csv")
write.csv(newdata4, "D:/refinery cost/emissions reduction by country CCS and clean hydrogen scenario.csv")
write.csv(newdata5, "D:/refinery cost/emissions reduction by region CCS and clean hydrogen scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic cost by region CCS and clean hydrogen scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic cost by configuration type CCS and clean hydrogen scenario.csv")
技术 = c("original carbon emissions","carbon emissions","total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost","energyefficiencypotential","bio.crudepotential","postcombustionatutilitiespotential","oxycombustionatutilitiespotential","postcombustionatFCCpotential","oxycombustionatFCCpotential",
       "ESMRpostcombustionatSMRpotential","biomassgasificationpotential","PVpotential")
length(数据集1$mydata.Refinery)
newdata = data.frame(数据集1$mydata.Refinery,rep(技术[1],1062),rep(0,1062),数据集1[,5:54])
colnames(newdata)<-c('炼油厂','类别',as.character(2020:2070))
length(数据集1$mydata.Refinery)
data = data.frame(数据集1$mydata.Refinery,rep(技术[2],1062),rep(0,1062),数据集1[,55:104])
colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
newdata = rbind(newdata,data)
for(i in 3:21){
  data = data.frame(数据集1$mydata.Refinery,rep(技术[i],1062),数据集1[,(105+51*(i-3)):(155+51*(i-3))])
  colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/emissions reduction and economic cost by refinery CCS and clean hydrogen scenario.csv")

newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis, Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,newdata5$Type, rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
colnames(newdata)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,newdata5$Type,rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
  colnames(data)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic cost by configuration type CCS and clean hydrogen scenario2.csv")

#Accelerated deployment
mydata = read.csv('D:/refinery cost/Accerlated deployment scenario.csv', sep=",", header=TRUE, na.strings = "")
mydata=as.data.frame(lapply(mydata, function(x) gsub("NA", 0, x)))
数据集 = data.frame(mydata[,177:226],as.numeric(mydata$Furnace.and.boilers)+as.numeric(mydata$Hydrogen.production)+as.numeric(mydata$FCC..kg.bbl.),
                 mydata[,239:288],mydata[,340:390],mydata[,2125:2583],mydata[,2584:3042])
 
# Convert all columns in the entire dataframe to numeric type
数据集 <- as.data.frame(lapply(数据集, function(x) as.numeric(as.character(x))))
数据集1 = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,mydata$退役次序,
                  数据集[,1:50]*数据集[,51]*365/1000,
                  数据集[,52:101]*365/1000,数据集[,102:152]*365/1000,数据集[,153:611]*365/1000,数据集[,612:1070]*365/1000,mydata$Refinery)
row_sums原始排放量 <- apply(数据集1[, 5:54], 1, sum)
row_sums减排后排放量 <- apply(数据集1[, 55:104], 1, sum)
减排量 <- row_sums原始排放量-row_sums减排后排放量
newresultCCS = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,row_sums原始排放量,row_sums减排后排放量,减排量)
newdata4 = aggregate(newresultCCS[,c(4:6)],by=list(Country = newresultCCS$mydata.Country),FUN=sum, na.rm = T)
newdata5 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
newdata6 = aggregate(数据集1[,c(105:155)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
newdata7 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
write.csv(newdata7, "D:/refinery cost/emissions reduction by country by type Accerlated deployment scenario.csv")
write.csv(newdata6, "D:/refinery cost/economic costs by country by type Accerlated deployment scenario.csv")
write.csv(newdata4, "D:/refinery cost/emissions reduction by country Accerlated deployment scenario.csv")
write.csv(newdata5, "D:/refinery cost/emissions reduction by region Accerlated deployment scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic costs by region Accerlated deployment scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic costs by configuration type Accerlated deployment scenario.csv")
技术 = c("original carbon emissions","carbon emissions","total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost","energyefficiencypotential","bio.crudepotential","postcombustionatutilitiespotential","oxycombustionatutilitiespotential","postcombustionatFCCpotential","oxycombustionatFCCpotential",
       "ESMRpostcombustionatSMRpotential","biomassgasificationpotential","PVpotential")
length(数据集1$mydata.Refinery)
newdata = data.frame(数据集1$mydata.Refinery,rep(技术[1],1062),rep(0,1062),数据集1[,5:54])
colnames(newdata)<-c('炼油厂','类别',as.character(2020:2070))
length(数据集1$mydata.Refinery)
data = data.frame(数据集1$mydata.Refinery,rep(技术[2],1062),rep(0,1062),数据集1[,55:104])
colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
newdata = rbind(newdata,data)
for(i in 3:21){
  data = data.frame(数据集1$mydata.Refinery,rep(技术[i],1062),数据集1[,(105+51*(i-3)):(155+51*(i-3))])
  colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/emissions reduction and economic costs by refinery Accerlated deployment scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis, Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,newdata5$Type, rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
colnames(newdata)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,newdata5$Type,rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
  colnames(data)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic costs by region and configuration type Accerlated deployment scenario.csv")

#Bio-refinery
mydata = read.csv('D:/refinery cost/bio-refinery scenario.csv', sep=",", header=TRUE, na.strings = "")
mydata=as.data.frame(lapply(mydata, function(x) gsub("NA", 0, x)))
数据集 = data.frame(mydata[,177:226],as.numeric(mydata$Furnace.and.boilers)+as.numeric(mydata$Hydrogen.production)+as.numeric(mydata$FCC..kg.bbl.),
                 mydata[,239:288],mydata[,340:390],mydata[,2125:2583],mydata[,2584:3042])
# Convert all columns in the entire dataframe to numeric type
数据集 <- as.data.frame(lapply(数据集, function(x) as.numeric(as.character(x))))
数据集1 = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,mydata$退役次序,
                  数据集[,1:50]*数据集[,51]*365/1000,
                  数据集[,52:101]*365/1000,数据集[,102:152]*365/1000,数据集[,153:611]*365/1000,数据集[,612:1070]*365/1000,mydata$Refinery)
row_sums原始排放量 <- apply(数据集1[, 5:54], 1, sum)
row_sums减排后排放量 <- apply(数据集1[, 55:104], 1, sum)
减排量 <- row_sums原始排放量-row_sums减排后排放量
newresultCCS = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,row_sums原始排放量,row_sums减排后排放量,减排量)
newdata4 = aggregate(newresultCCS[,c(4:6)],by=list(Country = newresultCCS$mydata.Country),FUN=sum, na.rm = T)
newdata5 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
newdata6 = aggregate(数据集1[,c(105:155)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
newdata7 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
write.csv(newdata7, "D:/refinery cost/emissions reduction by country and type bio-refinery scenario.csv")
write.csv(newdata6, "D:/refinery cost/economic costs by country and type bio-refinery scenario.csv")
write.csv(newdata4, "D:/refinery cost/emissions reduction by country bio-refinery scenario.csv")
write.csv(newdata5, "D:/refinery cost/emissions reduction by region bio-refinery scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic costs by region bio-refinery scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic costs by configuration type bio-refinery scenario.csv")
技术 = c("original carbon emissions","carbon emissions","total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost","energyefficiencypotential","bio.crudepotential","postcombustionatutilitiespotential","oxycombustionatutilitiespotential","postcombustionatFCCpotential","oxycombustionatFCCpotential",
       "ESMRpostcombustionatSMRpotential","biomassgasificationpotential","PVpotential")
length(数据集1$mydata.Refinery)
newdata = data.frame(数据集1$mydata.Refinery,rep(技术[1],1062),rep(0,1062),数据集1[,5:54])
colnames(newdata)<-c('炼油厂','类别',as.character(2020:2070))
length(数据集1$mydata.Refinery)
data = data.frame(数据集1$mydata.Refinery,rep(技术[2],1062),rep(0,1062),数据集1[,55:104])
colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
newdata = rbind(newdata,data)
for(i in 3:21){
  data = data.frame(数据集1$mydata.Refinery,rep(技术[i],1062),数据集1[,(105+51*(i-3)):(155+51*(i-3))])
  colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/emissions reduction and economic costs by refinery bio-refinery scenario.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis, Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,newdata5$Type, rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
colnames(newdata)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,newdata5$Type,rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
  colnames(data)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic costs by configuration type bio-refinery scenario2.csv")


#Acclerated deployment with bio-refinery
mydata = read.csv('D:/refinery cost/accelerated deployment with bio-refinery.csv', sep=",", header=TRUE, na.strings = "")
mydata=as.data.frame(lapply(mydata, function(x) gsub("NA", 0, x)))
数据集 = data.frame(mydata[,177:226],as.numeric(mydata$Furnace.and.boilers)+as.numeric(mydata$Hydrogen.production)+as.numeric(mydata$FCC..kg.bbl.),
                 mydata[,239:288],mydata[,340:390],mydata[,2125:2583],mydata[,2584:3042])
# Convert all columns in the entire dataframe to numeric type
数据集 <- as.data.frame(lapply(数据集, function(x) as.numeric(as.character(x))))
数据集1 = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,mydata$退役次序,
                  数据集[,1:50]*数据集[,51]*365/1000,
                  数据集[,52:101]*365/1000,数据集[,102:152]*365/1000,数据集[,153:611]*365/1000,数据集[,612:1070]*365/1000,mydata$Refinery)
row_sums原始排放量 <- apply(数据集1[, 5:54], 1, sum)
row_sums减排后排放量 <- apply(数据集1[, 55:104], 1, sum)
减排量 <- row_sums原始排放量-row_sums减排后排放量
newresultCCS = data.frame(mydata$Country,mydata$Region.Analysis,mydata$Final.Type,row_sums原始排放量,row_sums减排后排放量,减排量)
newdata4 = aggregate(newresultCCS[,c(4:6)],by=list(Country = newresultCCS$mydata.Country),FUN=sum, na.rm = T)
newdata5 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
newdata6 = aggregate(数据集1[,c(105:155)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
newdata7 = aggregate(数据集1[,c(5:104)],by=list(Country = 数据集1$mydata.Region.Analysis,Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
write.csv(newdata7, "D:/refinery cost/emissions reduction by country by type accelerated deployment with bio-refinery.csv")
write.csv(newdata6, "D:/refinery cost/economic costs by country by type accelerated deployment with bio-refinery.csv")
write.csv(newdata4, "D:/refinery cost/emissions reduction by country accelerated deployment with bio-refinery.csv")
write.csv(newdata5, "D:/refinery cost/emissions reduction by region accelerated deployment with bio-refinery.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],10),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic costs by country accelerated deployment with bio-refinery.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
i=1
newdata = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
colnames(newdata)<-c('国家','类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,rep(技术[i],3),newdata5[,(2+51*(i-1)):(52+51*(i-1))])
  colnames(data)<-c('国家','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic costs by configuration type accelerated deployment with bio-refinery.csv")
技术 = c("original carbon emissions","carbon emissions","total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost","energyefficiencypotential","bio.crudepotential","postcombustionatutilitiespotential","oxycombustionatutilitiespotential","postcombustionatFCCpotential","oxycombustionatFCCpotential",
       "ESMRpostcombustionatSMRpotential","biomassgasificationpotential","PVpotential")
length(数据集1$mydata.Refinery)
newdata = data.frame(数据集1$mydata.Refinery,rep(技术[1],1062),rep(0,1062),数据集1[,5:54])
colnames(newdata)<-c('炼油厂','类别',as.character(2020:2070))
length(数据集1$mydata.Refinery)
data = data.frame(数据集1$mydata.Refinery,rep(技术[2],1062),rep(0,1062),数据集1[,55:104])
colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
newdata = rbind(newdata,data)
for(i in 3:21){
  data = data.frame(数据集1$mydata.Refinery,rep(技术[i],1062),数据集1[,(105+51*(i-3)):(155+51*(i-3))])
  colnames(data)<-c('炼油厂','类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/emissions reduction and economic costs by refinery accelerated deployment with bio-refinery.csv")
newdata5 = aggregate(数据集1[,c(105:614)],by=list(Country = 数据集1$mydata.Region.Analysis, Type = 数据集1$mydata.退役次序),FUN=sum, na.rm = T)
head(newdata5)
技术 = c("total cost", "energyefficiencycost","bio.crudecost","postcombustionatutilitiescost","oxycombustionatutilitiescost","postcombustionatFCCcost","oxycombustionatFCCcost",
       "ESMRpostcombustionatSMRcost","biomassgasificationcost","PVcost")
i=1
newdata = data.frame(newdata5$Country,newdata5$Type, rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
colnames(newdata)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
for(i in 2:10){
  data = data.frame(newdata5$Country,newdata5$Type,rep(技术[i],10),newdata5[,(3+51*(i-1)):(53+51*(i-1))])
  colnames(data)<-c('国家',"炼油厂类型",'类别',as.character(2020:2070))
  newdata = rbind(newdata,data)
}
write.csv(newdata, "D:/refinery cost/economic cosys by region by configuration type accelerated deployment with bio-refinery.csv")

