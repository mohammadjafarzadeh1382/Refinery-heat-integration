#Uncertainty analysis
library(parallel)
library(triangle)
detectCores(logical=F)
cl<-makeCluster( )#######You can set it based on the number of cores on your computer.
func<-function(x){
  library(triangle)
  mydata = read.csv('D:/refinery cost/Announced Pledges Scenario.csv', sep=",", header=TRUE, na.strings = "")
  mydata1 = read.csv('D:/refinery cost/Uncertainty of emissions.csv', sep=",", header=TRUE, na.strings = "")
  mydata2 = read.csv('D:/refinery cost/Uncertainty of economic cost.csv', sep=",", header=TRUE, na.strings = "")
  
  #####uncertainty of retrofitting windows and periods
  mydata$Low.carbon.window <- mapply(
    function(min, max, mode) rtriangle(1, a = min, b = max, c = mode),
    (mydata$Low.carbon.window - mydata$Low.carbon.window * 0.3),  # min
    (mydata$Low.carbon.window + mydata$Low.carbon.window * 0.3),  # max
    mydata$Low.carbon.window                                             # mode
  )
  
  mydata$Low.carbon.retrofit <- mapply(
    function(min, max, mode) rtriangle(1, a = min, b = max, c = mode),
    (mydata$Low.carbon.retrofit - mydata$Low.carbon.retrofit * 0.3),  # min
    (mydata$Low.carbon.retrofit + mydata$Low.carbon.retrofit * 0.3),  # max
    mydata$Low.carbon.retrofit                                             # mode
  )
  
  #####uncertainty for emissions
  mydata$Furnace.and.boilers <- mapply(
    function(min, max, mode) rtriangle(1, a = min, b = max, c = mode),
    (mydata$Furnace.and.boilers - mydata1$sd.of.Furnace.and.boilers..kg.bbl.* 1.645),  # min
    (mydata$Furnace.and.boilers + mydata1$sd.of.Furnace.and.boilers..kg.bbl. * 1.645),  # max
    mydata$Furnace.and.boilers                                             # mode
  )
  mins <- pmax(0,  mydata$FCC..kg.bbl. - mydata1$sd.of.FCC..kg.bbl. * 1.645)  # 下界截断为 ≥ 0
  maxs <-       mydata$FCC..kg.bbl. + mydata1$sd.of.FCC..kg.bbl. * 1.645      # 上界
  modes <-      mydata$FCC..kg.bbl.                                      # 众数
  mydata$FCC..kg.bbl. <- mapply(
    function(min, max, mode) rtriangle(1, a = min, b = max, c = mode),
    mins, maxs, modes
  )
  mins <- pmax(0,  mydata$Hydrogen.production - mydata1$sd.of.Hydrogen.production..kg.bbl. * 1.645)  # 下界截断为 ≥ 0
  maxs <-       mydata$Hydrogen.production + mydata1$sd.of.Hydrogen.production..kg.bbl. * 1.645      # 上界
  modes <-      mydata$Hydrogen.production                                      # 众数
  mydata$Hydrogen.production <- mapply(
    function(min, max, mode) rtriangle(1, a = min, b = max, c = mode),
    mins, maxs, modes
  )
  options(warn = -1)
  mydata[is.na(mydata)] <- 0
  for (k in 1:50) {
    #k=21
    aa = mydata[which(mydata$Start.Year <= 2020+k),]
    thresholds <- aa[, 1866]  # 保存第 1866 列的值
    #确保最后一个改造周期无改造技术
    a <- suppressWarnings(aa[mapply(function(row, threshold) sum(row != 0) > threshold, 
                                    split(aa[, (125+k):175], row(aa)), thresholds), ])
    bb = a[which((k+2020-a$Start.Year-a$Low.carbon.window)>=0),]
    which(bb$Refinery=="Mumbai II")
    #bb1 = bb
    #bb1 <- bb[apply(bb[, 390:(390+k)], 1, function(row) {
    # 过滤掉 'none' 的值
    #  non_none_values <- row[row != 'none']
    
    # 获取不重复的非 'none' 值，并检查是否不超过 5 个
    #  length(unique(non_none_values)) < 5
    #}), ]
    # Define the column range
    cols_to_check <- 390:(390 + k)
    # Apply the function to each column
    #清除掉bb中非none值中重复的最前面的值
    if(length(bb$X)==0){bb = bb}else{
      bb[, cols_to_check] <- t(apply(bb[, cols_to_check], 1, function(row) {
        # Identify non-'none' values and their last occurrences
        non_none_values <- row[row != 'none']
        last_occurrences <- rev(duplicated(rev(non_none_values)))
        
        # Set earlier duplicates to 'none'
        row[row != 'none'][last_occurrences] <- 'none'
        return(row)
      }))
    }
    #选取bb中生命周期结束的设备，并进行改造
    filter_rows <- function(row) {
      for (col_index in 390:(390 + k)) {
        if (row[col_index] %in% c('biomassgasification')) {
          if ((k - (col_index - 390)) >= 40) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('PV')) {
          if ((k - (col_index - 390)) >= 40) {
            return(TRUE)
          }
        } else if (row[col_index] == 'eSMRpostcombustionatSMR') {
          if ((k - (col_index - 390)) >= 25) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('postcombustionatutilities')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('oxycombustionatutilities')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('postcombustionatFCC')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('oxycombustionatFCC')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('energyefficiency')) {
          if ((k - (col_index - 390)) > 50) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('biocrude')) {
          if ((k - (col_index - 390)) > 50) {
            return(TRUE)
          }
        }
      }
      return(FALSE)
    }
    bb2 <- bb[apply(bb, 1, filter_rows), ]
    cols <- 390:(390 + k)
    
    bb2 <- bb2[!apply(bb2[, cols], 1, function(row) {
      any(row == "PV") && any(row == "eSMRpostcombustionatSMR")
    }), ]
    #bb3 <- bb1[apply(bb1, 1, filter_rows), ]
    #bb2[,390:(390+k)] = bb3[,390:(390+k)]
    #选取按照周期本应进行改造的设备
    # Define the range of columns (390 to 390 + k)
    col_range <- 390:(390 + k)
    # Find the last non-"none" column position for each row within the specified column range
    last_non_none_positions <- apply(bb[, col_range], 1, function(row) {
      # Get positions of non-"none" values
      non_none_positions <- which(row != "none")
      
      # Return the maximum position if any non-"none" values exist; otherwise return NA
      if (length(non_none_positions) > 0) {
        return(max(non_none_positions))
      } else {
        return(-10000)
      }
    })
    # Calculate the condition (k - last_non_none_position > column 1866 value)
    condition <- (k - (last_non_none_positions-1)) > (bb[, 1866]-5)
    
    # Select the rows where the condition is TRUE and last_non_none_positions is not NAb[c,8]=="Hydroskimming"|b[c,8]=="Medium (GO-HC)"|b[c,8]=="Mediumn (FCC&GO-HC)"|b[c,8]=="Medium (FCC)"
    selected_rows <- bb[condition, ]
    head(mydata$退役次序)
    selected_rows11 <- selected_rows[which(selected_rows$退役次序==1|selected_rows$退役次序==2),]
    selected_rows22 <- selected_rows[which(selected_rows$退役次序==3),]
    selected_rows1 <- selected_rows11[which(selected_rows11$FCC..kg.bbl.==0),]
    selected_rows2 <- selected_rows11[which(selected_rows11$FCC..kg.bbl.!=0),]
    selected_rows3 <- selected_rows22[which(selected_rows22$FCC..kg.bbl.==0),]
    selected_rows4 <- selected_rows22[which(selected_rows22$FCC..kg.bbl.!=0),]
    which(selected_rows4$Refinery=="Mumbai II")
    # 过滤掉 'none' 的值
    # 获取不重复的非 'none' 值，并检查是否不超过 5 个
    selected_rows1 <- selected_rows1[apply(selected_rows1[, 390:(390+k)], 1, function(row) {
      non_none_values <- row[row != 'none' & row != 'energyefficiency']
      length(unique(non_none_values)) < 2
    }), ]
    selected_rows2 <- selected_rows2[apply(selected_rows2[, 390:(390+k)], 1, function(row) {
      non_none_values <- row[row != 'none' & row != 'energyefficiency']
      length(unique(non_none_values)) < 3
    }), ]
    if(k<=20){
      selected_rows3 <- selected_rows3[apply(selected_rows3[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 2
      }), ]
      selected_rows4 <- selected_rows4[apply(selected_rows4[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 3
      }), ]
    }else{
      selected_rows3 <- selected_rows3[apply(selected_rows3[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 3
      }), ]
      selected_rows4 <- selected_rows4[apply(selected_rows4[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 4
      }), ] 
    }
    selected_rows <- rbind(selected_rows1,selected_rows2,selected_rows3,selected_rows4)
    combined_rows <- rbind(bb2, selected_rows)
    combined_unique_rows <- unique(combined_rows)
    b = combined_unique_rows
    #b[which(b$Refinery=='Jurong Island I'),]
    if (length(b$X) == 0){aaa = mydata} else{
      for (c in 1:length(b$Refinery)){
        #b[c,]$Final.Type
        #c=7,k=5
        # Define the dataset f
        g <- as.vector(unlist(b[c,391:(390+k)]))
        f <- unique(g)
        f <- f[f != "none"]
        #uncertainty of mitigation potential
        if(b[c,]$退役次序==3|b[c,]$退役次序==2){
          UNpa1 = rtriangle(1, a = 0, b = 0.16+0.16*0.3, c = 0.16)
          UNpa2 = rtriangle(1, a = 0, b = 0.145849923+0.145849923*0.3, c = 0.145849923)
          UNpa3 = rtriangle(1, a = 0, b = 0.050329886+0.050329886*0.3, c = 0.050329886)
          UNpa4 = rtriangle(1, a = 0, b = 0.05692758+0.05692758*0.3, c = 0.05692758)
        }else{
          UNpa1 = rtriangle(1, a = 0.16-0.16*0.3*1.645, b = 0.16+0.16*0.3, c = 0.16)
          UNpa2 = rtriangle(1, a = 0.145849923-0.145849923*0.3, b = 0.145849923+0.145849923*0.3, c = 0.145849923)
          UNpa3 = rtriangle(1, a = 0.050329886-0.050329886*0.3, b = 0.050329886+0.050329886*0.3, c = 0.050329886)
          UNpa4 = rtriangle(1, a = 0.05692758-0.05692758*0.3, b = 0.05692758+0.05692758*0.3, c = 0.05692758) 
        }
        UNpa5 = rtriangle(1, a = 0.85-0.85*0.3, b = 1, c = 0.85)
        UNpa6 = rtriangle(1, a = 0.87-0.87*0.3, b = 1, c = 0.87)
        UNpa7 = rtriangle(1, a = 0.90-0.90*0.3, b = 1, c = 0.90)
        UNpa8 = rtriangle(1, a = 0.99-0.99*0.3, b = 1, c = 0.99)
        UNpa9 = rtriangle(1, a = 0.95-0.95*0.3, b = 1, c = 0.95)
        UNpa10 = rtriangle(1, a = 1-1*0.3, b = 1, c = 1)
        UNpa1X = rtriangle(1, a = 0.486-0.486*0.3, b = 0.486+0.486*0.3, c = 0.486)
        UNpa11 = rtriangle(1, a = 30.8-30.8*0.3, b = 30.8+30.8*0.3, c = 30.8)
        UNpa12 = rtriangle(1, a = 3.95-3.95*0.3, b = 3.95+3.95*0.3, c = 3.95)
        UNpa13 = rtriangle(1, a = 15.6-15.6*0.3, b = 15.6+15.6*0.3, c = 15.6)
        UNpa14 = rtriangle(1, a = 15.45-15.45*0.3, b = 15.45+15.45*0.3, c = 15.45)
        UNpaFuel1 = rtriangle(1, a = 0.0673-0.0673*0.3, b = 0.0673+0.0673*0.3, c = 0.0673)
        UNpaFuel2 = rtriangle(1, a = 0.05631-0.05631*0.3, b = 0.0673+0.05631*0.3, c = 0.05631)
        EFC = (b[c,230]-b[c,2020])*UNpa1+b[c,2020]*UNpa2+(UNpa3+UNpa4)*(b[c,231]+b[c,232])
        #生物原油的减排量
        BC = rtriangle(1, a = b[c,3042]-b[c,3042]*0.3*1.645, b = b[c,3042]+b[c,3042]*0.3*1.645, c = b[c,3042])
        
        if (any(grepl("energyefficiency", g))) {
          #熔炉和锅炉的减排量
          PCFB = (b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa5-(b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa5*(3.85*UNpaFuel1+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
          OCFB = (b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa6-(b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa6*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
          #FCC的减排量
          PCF = b[c,232]*(1-UNpa3-UNpa4)*UNpa7-b[c,232]*(1-UNpa3-UNpa4)*UNpa7*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
          OCF = b[c,232]*(1-UNpa3-UNpa4)*UNpa8-b[c,232]*(1-UNpa3-UNpa4)*UNpa8*(0.01*UNpaFuel1+0.37*3.6*0.3283*b[c,288+k]/b[c,288])-b[c,234]*3*(0.07*UNpaFuel1+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
          #SMR的减排量
          ESMRCCS = b[c,231]*(1-UNpa3-UNpa4)*UNpa1X+b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
          BG = b[c,231]*(1-UNpa3-UNpa4)-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*UNpaFuel2*b[c,233]
          SPV = b[c,231]*(1-UNpa3-UNpa4)*UNpa10
          SMRCCS = b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        } else {
          #熔炉和锅炉的减排量
          PCFB = b[c,230]*UNpa5-b[c,230]*UNpa5*(3.85*UNpaFuel1+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
          OCFB = b[c,230]*UNpa6-b[c,230]*UNpa6*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
          #FCC的减排量
          PCF = b[c,232]*UNpa7-b[c,232]*UNpa7*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
          OCF = b[c,232]*UNpa8-b[c,232]*UNpa8*(0.01*UNpaFuel1+0.37*3.6*0.3283*b[c,288+k]/b[c,288])+b[c,234]*3*(0.07*UNpaFuel1+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
          #SMR的减排量
          ESMRCCS = b[c,231]*UNpa1X+b[c,231]*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
          BG = b[c,231]-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*UNpaFuel2*b[c,233]
          SPV = b[c,231]*UNpa10
          SMRCCS = b[c,231]*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        }
        #PCS = b[c,231]*0.05+b[c,231]*0.95*(5.97*(1.07564*0.05631+0.00536*0.3283*b[c,288+k]/b[c,288])+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        #uncertainty of economic costs
        CEFC = ((b[c,230]-b[c,2020])*UNpa1*UNpa11+b[c,2020]*UNpa2*UNpa12+(UNpa3*UNpa13+UNpa4*UNpa14)*(b[c,231]+b[c,232]))/1000/1.03^k#后续更改
        
        Ee = rtriangle(1, a = mydata2[k,2], b = mydata2[k,3], c = mydata2[k,4])
        Ii = rtriangle(1, a = mydata2[50+k,2], b = mydata2[50+k,3], c = mydata2[50+k,4])
        Jj = rtriangle(1, a = mydata2[100+k,2], b = mydata2[100+k,3], c = mydata2[100+k,4])
        Hh = rtriangle(1, a = mydata2[150+k,2], b = mydata2[150+k,3], c = mydata2[150+k,4])
        Gg = rtriangle(1, a = mydata2[200+k,2], b = mydata2[200+k,3], c = mydata2[200+k,4])
        Jjj = rtriangle(1, a = mydata2[250+k,2], b = mydata2[250+k,3], c = mydata2[250+k,4])
        Kk = rtriangle(1, a = mydata2[300+k,2], b = mydata2[300+k,3], c = mydata2[300+k,4])
        Ll = rtriangle(1, a = mydata2[350+k,2], b = mydata2[350+k,3], c = mydata2[350+k,4])
        Mm = rtriangle(1, a = mydata2[400+k,2], b = mydata2[400+k,3], c = mydata2[400+k,4])
        Nn = rtriangle(1, a = mydata2[450+k,2], b = mydata2[450+k,3], c = mydata2[450+k,4])
        
        #生物原油的减排成本
        CBC = Ee-b[c,3042+k]#后续更改
        #熔炉和锅炉的减排成本
        CPCFB = Ii*PCFB
        COCFB = Jj*OCFB
        #熔炉和锅炉的减排成本
        CPCF = Hh*PCF
        COCF = Gg*OCF
        #CPCS = b[c,640+k]
        CESMRCCS = (Nn-Mm)*b[c,233]+Jjj*SMRCCS
        CBG = (Kk-Mm)*b[c,233]
        CSPV = (Ll-Mm)*b[c,233]
        #能源效率提升技术的每kgCO2减排成本
        ACEFC = CEFC/EFC
        #生物原油的每kgCO2减排成本
        ACBC = CBC/BC
        #熔炉和锅炉的每kgCO2减排成本
        ACPCFB = Ii
        ACOCFB = Jj
        #FCC的每kgCO2减排成本
        ACPCF = Hh
        ACOCF = Gg
        #CPCS = b[c,640+k]
        #加氢装置的每kgCO2减排成本
        ACESMRCCS = ((Nn-Mm)*b[c,233]+Jjj*SMRCCS)/ESMRCCS
        ACBG = CBG/BG
        ACSPV = CSPV/SPV
        #CBG = b[c,690+k]*b[c,233]/(b[c,231]-g)+100000000
        #CSPV = b[c,740+k]*b[c,233]/(b[c,231]-jj)+100000000
        
        # Define the datasets
        energyefficiency = c('energyefficiency',CEFC,EFC,0,ACEFC,50)
        biocrude = c('biocrude',CBC,BC,51,ACBC,50)
        postcombustionatutilities = c('postcombustionatutilities',CPCFB,PCFB,102,ACPCFB,30)
        oxycombustionatutilities = c('oxycombustionatutilities',COCFB,OCFB,153,ACOCFB,30)
        postcombustionatFCC = c('postcombustionatFCC',CPCF,PCF,204,ACPCF,30)
        oxycombustionatFCC = c('oxycombustionatFCC',COCF,OCF,255,ACOCF,30)
        eSMRpostcombustionatSMR = c('eSMRpostcombustionatSMR',CESMRCCS,ESMRCCS,306,ACESMRCCS,25)
        biomassgasification = c('biomassgasification',CBG,BG,357,ACBG,40)
        PV = c('PV',CSPV,SPV,408,ACSPV,40)
        dataseta <- data.frame(energyefficiency)
        datasetb <- data.frame(biocrude)
        if(k<=10){datasetc <- data.frame(oxycombustionatutilities)}else{datasetc <- data.frame(postcombustionatutilities, oxycombustionatutilities)}
        datasetd <- data.frame(postcombustionatFCC, oxycombustionatFCC)
        if(k<=10){datasete <- data.frame(eSMRpostcombustionatSMR, biomassgasification)}else{datasete <- data.frame(eSMRpostcombustionatSMR, biomassgasification, PV)}
        datasetc1 <- data.frame(postcombustionatutilities, oxycombustionatutilities)
        datasete1 <- data.frame(eSMRpostcombustionatSMR,biomassgasification,PV)
        # List of datasetsunique(mydata[,8])
        if(b[c,8]=="Hydroskimming"|b[c,8]=="Medium (GO-HC)"|b[c,8]=="Mediumn (FCC&GO-HC)"|b[c,8]=="Medium (FCC)"){
          if(b[c,232]!=0&b[c,226]<=2050&k<=5){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          }else if(b[c,232]!=0&b[c,226]>2050&k<=10){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]<=2050&k<=5){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]>2050&k<=10){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]<=2050&k>5){
            datasets <- list(datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]>2050&k>10){
            datasets <- list(datasetc = datasetc, datasete = datasete)
          }else{
            datasets <- list(datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          }
        }else{
          if(k<=20){
            if(b[c,232]!=0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]!=0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k>5){
              datasets <- list(datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k>10){
              datasets <- list(datasetc = datasetc, datasete = datasete)
            }else{
              datasets <- list(datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            } 
          }else{
            if(b[c,232]!=0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]!=0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k>5){
              datasets <- list(datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k>10){
              datasets <- list(datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else{
              datasets <- list(datasetb = datasetb, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            } 
          } 
        }
        datasets1 <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc1, datasetd = datasetd, datasete = datasete1)
        non_none_elements <- g[g != "none"]
        positions <- which(g != "none")
        收集 = data.frame(Element = non_none_elements, Position = positions)
        library(dplyr)
        extracted_list <- lapply(datasets1, function(df) df[, names(df) %in% 收集$Element, drop = FALSE])
        年份 <- data.frame(
          Element = unlist(bind_cols(extracted_list)[1,]),
          Year = unlist(bind_cols(extracted_list)[6,])
        )
        if(length(年份)==0){result=c()}else{
          colnames(年份) = c("Element","Year")
          merged_data <- merge(收集, 年份, by = "Element")
          result <- merged_data[(k-merged_data$Position+1) > as.numeric(merged_data$Year), ]}
        # Remove datasets that contain any elements from f
        filtered_datasets <- Filter(function(df) {!any(colnames(df) %in% f)}, datasets)
        if(length(f)==0){
          if(b[c,226]<=2050&k<=5){
            #统计技术
            mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }else if(b[c,226]>2050&k<=10){
            #统计技术
            mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k] 
          }else{
            # 找到每个dataset的第三行值
            third_row_values <- sapply(filtered_datasets, function(x) {
              if (is.data.frame(x)) {
                return(max(as.numeric(x[3,]), na.rm = TRUE))
              } else {
                return(as.numeric(x[3]))
              }
            })
            # 找到第三行中最大值对应的dataset
            max_third_row_dataset <- names(which.max(third_row_values))
            # 提取该dataset
            selected_dataset <- filtered_datasets[[max_third_row_dataset]]
            # 找到第五行值最小的列
            min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
            min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
            #统计技术
            mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }
          #计算总减排量
          mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                          mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                          +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
          #计算总成本
          mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
            mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
            +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
        }else if(
          length(unlist(result[1]))!=0
        ){
          g[unlist(result[2])]="none"
          f <- unique(g)
          f <- f[f != "none"]
          technology = c()
          for (i in 1:length(f)) {
            #i=1
            # Find datasets containing 'biocrude'
            biocrude_columns <- lapply(datasets1, function(df) {
              if (any(grepl(f[i], df))) {
                return(df[, grepl(f[i], df)])
              }
              return(NULL)
            })
            
            # Filter out NULL elements
            columns <- Filter(Negate(is.null), biocrude_columns)
            
            # Display the datasets containing 'biocrude'
            second_elements <- lapply(columns, function(df) df[2])
            columns = c(unlist(columns),which(g==lapply(columns, function(df) df[1])))
            columns[2:7] <- lapply(columns[2:7], as.numeric)
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            if(columns[1]=='biocrude'){
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }else{
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }
            technology = rbind(technology, columns)
          }
          colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
          target_dataset <- datasets1[[which(sapply(datasets1, function(df) result[1,1] %in% colnames(df)))]]
          # 提取第五行，并将其转换为数值类型，排除列名行
          fifth_row <- as.numeric(target_dataset[5, ])
          # 找到第五行中数值最小的那列的索引
          min_column_index <- which.min(fifth_row)
          # 提取该列
          min_column_extracted <- target_dataset[, min_column_index, drop=FALSE]
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算总减排量
          mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                          mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                          +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
          #计算总成本
          mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
            mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
            +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
        }else{
          #找到已经使用的技术
          technology = c()
          for (i in 1:length(f)) {
            #i=1
            # Find datasets containing 'biocrude'
            biocrude_columns <- lapply(datasets1, function(df) {
              if (any(grepl(f[i], df))) {
                return(df[, grepl(f[i], df)])
              }
              return(NULL)
            })
            
            # Filter out NULL elements
            columns <- Filter(Negate(is.null), biocrude_columns)
            
            # Display the datasets containing 'biocrude'
            second_elements <- lapply(columns, function(df) df[2])
            columns = c(unlist(columns),which(g==lapply(columns, function(df) df[1])))
            columns[2:7] <- lapply(columns[2:7], as.numeric)
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            head(mydata[which(mydata$Refinery == b[c,2]),176:180])
            #计算成本
            if(columns[1]=='biocrude'){
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }else{
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }
            technology = rbind(technology, columns)
          }
          colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
          #,"所在技术部署位置"
          # 找到每个dataset的第三行值
          third_row_values <- sapply(filtered_datasets, function(x) {
            if (is.data.frame(x)) {
              return(max(as.numeric(x[3,]), na.rm = TRUE))
            } else {
              return(as.numeric(x[3]))
            }
          })
          # 找到第三行中最大值对应的dataset
          max_third_row_dataset <- names(which.max(third_row_values))
          # 提取该dataset
          selected_dataset <- filtered_datasets[[max_third_row_dataset]]
          # 找到第五行值最小的列
          min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
          min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算总减排量
          mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                          mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                          +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
          #计算总成本
          mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
            mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
            +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
        }
      }
    }
    if(length(b$X)==0){aaa=mydata}else{aaa = mydata[-b$X,]}
    X = aaa[which(aaa[,125+k] > 0),]
    for (x in 1:length(X$Refinery)) {
      #x=1
      if (mydata[which(mydata$Refinery == X[x,2]),12] == 2020+k){
        #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
        #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
        #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
        #总减排成本
        mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = 0
        #减排量
        mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = 0
        #计算总减排量
        mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
      }else{
        #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
        #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
        #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
        #总减排成本(aaa[which(aaa$Refinery == X[x,2]),2073+k]-aaa[which(aaa$Refinery == X[x,2]),3042+k])
        if(k==1){
          mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = aaa[which(aaa$Refinery == X[x,2]),2124-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = aaa[which(aaa$Refinery == X[x,2]),2175-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = aaa[which(aaa$Refinery == X[x,2]),2226-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = aaa[which(aaa$Refinery == X[x,2]),2277-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = aaa[which(aaa$Refinery == X[x,2]),2328-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = aaa[which(aaa$Refinery == X[x,2]),2379-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = aaa[which(aaa$Refinery == X[x,2]),2430-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = aaa[which(aaa$Refinery == X[x,2]),2481-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = aaa[which(aaa$Refinery == X[x,2]),2532-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          #减排量
          mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = aaa[which(aaa$Refinery == X[x,2]),2583-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = aaa[which(aaa$Refinery == X[x,2]),2634-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = aaa[which(aaa$Refinery == X[x,2]),2685-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = aaa[which(aaa$Refinery == X[x,2]),2736-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = aaa[which(aaa$Refinery == X[x,2]),2787-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = aaa[which(aaa$Refinery == X[x,2]),2838-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = aaa[which(aaa$Refinery == X[x,2]),2889-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = aaa[which(aaa$Refinery == X[x,2]),2940-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = aaa[which(aaa$Refinery == X[x,2]),2991-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        }else{
          mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = aaa[which(aaa$Refinery == X[x,2]),2124-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = aaa[which(aaa$Refinery == X[x,2]),2175-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]*
            (aaa[which(aaa$Refinery == X[x,2]),2073+k]-aaa[which(aaa$Refinery == X[x,2]),3042+k])/(aaa[which(aaa$Refinery == X[x,2]),2072+k]-aaa[which(aaa$Refinery == X[x,2]),3041+k])
          mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = aaa[which(aaa$Refinery == X[x,2]),2226-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = aaa[which(aaa$Refinery == X[x,2]),2277-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = aaa[which(aaa$Refinery == X[x,2]),2328-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = aaa[which(aaa$Refinery == X[x,2]),2379-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = aaa[which(aaa$Refinery == X[x,2]),2430-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = aaa[which(aaa$Refinery == X[x,2]),2481-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = aaa[which(aaa$Refinery == X[x,2]),2532-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          #减排量
          mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = aaa[which(aaa$Refinery == X[x,2]),2583-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = aaa[which(aaa$Refinery == X[x,2]),2634-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = aaa[which(aaa$Refinery == X[x,2]),2685-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = aaa[which(aaa$Refinery == X[x,2]),2736-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = aaa[which(aaa$Refinery == X[x,2]),2787-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = aaa[which(aaa$Refinery == X[x,2]),2838-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = aaa[which(aaa$Refinery == X[x,2]),2889-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = aaa[which(aaa$Refinery == X[x,2]),2940-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = aaa[which(aaa$Refinery == X[x,2]),2991-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        }
        #计算总减排量
        mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
      }
    }
  }
  kkkk = sample(1:10000000000,1)
  write.csv(mydata, paste("D:/refinery cost/Uncertainty of ealy biorefinery scenario/","AnnouncedPledgesScenario",kkkk,".csv",sep=""))
}
# Set folder path
folder_path <- "D:/refinery cost/Uncertainty of ealy biorefinery scenario"

# Loop until the number of files reaches 10000.
while (TRUE) {
  # Get the number of files in the folder
  file_list <- list.files(folder_path)
  file_count <- length(file_list)
  
  if (file_count < 10000) {
    result <- tryCatch({
      # Code that may cause errors
      parLapply(cl,1:XX,func)#######You can set it based on the number of cores on your computer.
    }, error = function(e) {
      # Actions to perform when an error occurs
      cat("An error occurred: ", conditionMessage(e), "\n")
      # Here you can add your desired error handling logic, or choose to skip it.
      z <- NA  # Assign an appropriate value to skip the error
    })
    cat("File count is less than 10000. Continuing with code execution...\n")
    # Continue running other operations
  } else {
    # Exit the loop when the number of files reaches 10,000.
    cat("File count is now 10000. Exiting the loop...\n")
    break
  }
}


#Sensitivity analysis
#For emissions
library(parallel)
library(triangle)
detectCores(logical=F)
cl<-makeCluster( )#######You can set it based on the number of cores on your computer.
func<-function(x){
  library(triangle)
  mydata = read.csv('D:/refinery cost/Announced Pledges Scenario.csv', sep=",", header=TRUE, na.strings = "")
  mydata1 = read.csv('D:/refinery cost/Uncertainty of emissions.csv', sep=",", header=TRUE, na.strings = "")
  mydata2 = read.csv('D:/refinery cost/Uncertainty of economic cost.csv', sep=",", header=TRUE, na.strings = "")
  
  #####uncertainty for emissions
  mydata$Furnace.and.boilers <- mapply(
    function(min, max, mode) rtriangle(1, a = min, b = max, c = mode),
    (mydata$Furnace.and.boilers - mydata1$sd.of.Furnace.and.boilers..kg.bbl.* 1.645),  # min
    (mydata$Furnace.and.boilers + mydata1$sd.of.Furnace.and.boilers..kg.bbl. * 1.645),  # max
    mydata$Furnace.and.boilers                                             # mode
  )
  mins <- pmax(0,  mydata$FCC..kg.bbl. - mydata1$sd.of.FCC..kg.bbl. * 1.645)  # 下界截断为 ≥ 0
  maxs <-       mydata$FCC..kg.bbl. + mydata1$sd.of.FCC..kg.bbl. * 1.645      # 上界
  modes <-      mydata$FCC..kg.bbl.                                      # 众数
  mydata$FCC..kg.bbl. <- mapply(
    function(min, max, mode) rtriangle(1, a = min, b = max, c = mode),
    mins, maxs, modes
  )
  mins <- pmax(0,  mydata$Hydrogen.production - mydata1$sd.of.Hydrogen.production..kg.bbl. * 1.645)  # 下界截断为 ≥ 0
  maxs <-       mydata$Hydrogen.production + mydata1$sd.of.Hydrogen.production..kg.bbl. * 1.645      # 上界
  modes <-      mydata$Hydrogen.production                                      # 众数
  mydata$Hydrogen.production <- mapply(
    function(min, max, mode) rtriangle(1, a = min, b = max, c = mode),
    mins, maxs, modes
  )
  options(warn = -1)
  mydata[is.na(mydata)] <- 0
  for (k in 1:50) {
    #k=21
    aa = mydata[which(mydata$Start.Year <= 2020+k),]
    thresholds <- aa[, 1866]  # 保存第 1866 列的值
    #确保最后一个改造周期无改造技术
    a <- suppressWarnings(aa[mapply(function(row, threshold) sum(row != 0) > threshold, 
                                    split(aa[, (125+k):175], row(aa)), thresholds), ])
    bb = a[which((k+2020-a$Start.Year-a$Low.carbon.window)>=0),]
    which(bb$Refinery=="Mumbai II")
    #bb1 = bb
    #bb1 <- bb[apply(bb[, 390:(390+k)], 1, function(row) {
    # 过滤掉 'none' 的值
    #  non_none_values <- row[row != 'none']
    
    # 获取不重复的非 'none' 值，并检查是否不超过 5 个
    #  length(unique(non_none_values)) < 5
    #}), ]
    # Define the column range
    cols_to_check <- 390:(390 + k)
    # Apply the function to each column
    #清除掉bb中非none值中重复的最前面的值
    if(length(bb$X)==0){bb = bb}else{
      bb[, cols_to_check] <- t(apply(bb[, cols_to_check], 1, function(row) {
        # Identify non-'none' values and their last occurrences
        non_none_values <- row[row != 'none']
        last_occurrences <- rev(duplicated(rev(non_none_values)))
        
        # Set earlier duplicates to 'none'
        row[row != 'none'][last_occurrences] <- 'none'
        return(row)
      }))
    }
    #选取bb中生命周期结束的设备，并进行改造
    filter_rows <- function(row) {
      for (col_index in 390:(390 + k)) {
        if (row[col_index] %in% c('biomassgasification')) {
          if ((k - (col_index - 390)) >= 40) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('PV')) {
          if ((k - (col_index - 390)) >= 40) {
            return(TRUE)
          }
        } else if (row[col_index] == 'eSMRpostcombustionatSMR') {
          if ((k - (col_index - 390)) >= 25) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('postcombustionatutilities')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('oxycombustionatutilities')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('postcombustionatFCC')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('oxycombustionatFCC')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('energyefficiency')) {
          if ((k - (col_index - 390)) > 50) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('biocrude')) {
          if ((k - (col_index - 390)) > 50) {
            return(TRUE)
          }
        }
      }
      return(FALSE)
    }
    bb2 <- bb[apply(bb, 1, filter_rows), ]
    cols <- 390:(390 + k)
    
    bb2 <- bb2[!apply(bb2[, cols], 1, function(row) {
      any(row == "PV") && any(row == "eSMRpostcombustionatSMR")
    }), ]
    #bb3 <- bb1[apply(bb1, 1, filter_rows), ]
    #bb2[,390:(390+k)] = bb3[,390:(390+k)]
    #选取按照周期本应进行改造的设备
    # Define the range of columns (390 to 390 + k)
    col_range <- 390:(390 + k)
    # Find the last non-"none" column position for each row within the specified column range
    last_non_none_positions <- apply(bb[, col_range], 1, function(row) {
      # Get positions of non-"none" values
      non_none_positions <- which(row != "none")
      
      # Return the maximum position if any non-"none" values exist; otherwise return NA
      if (length(non_none_positions) > 0) {
        return(max(non_none_positions))
      } else {
        return(-10000)
      }
    })
    # Calculate the condition (k - last_non_none_position > column 1866 value)
    condition <- (k - (last_non_none_positions-1)) > (bb[, 1866]-5)
    
    # Select the rows where the condition is TRUE and last_non_none_positions is not NAb[c,8]=="Hydroskimming"|b[c,8]=="Medium (GO-HC)"|b[c,8]=="Mediumn (FCC&GO-HC)"|b[c,8]=="Medium (FCC)"
    selected_rows <- bb[condition, ]
    head(mydata$退役次序)
    selected_rows11 <- selected_rows[which(selected_rows$退役次序==1|selected_rows$退役次序==2),]
    selected_rows22 <- selected_rows[which(selected_rows$退役次序==3),]
    selected_rows1 <- selected_rows11[which(selected_rows11$FCC..kg.bbl.==0),]
    selected_rows2 <- selected_rows11[which(selected_rows11$FCC..kg.bbl.!=0),]
    selected_rows3 <- selected_rows22[which(selected_rows22$FCC..kg.bbl.==0),]
    selected_rows4 <- selected_rows22[which(selected_rows22$FCC..kg.bbl.!=0),]
    which(selected_rows4$Refinery=="Mumbai II")
    # 过滤掉 'none' 的值
    # 获取不重复的非 'none' 值，并检查是否不超过 5 个
    selected_rows1 <- selected_rows1[apply(selected_rows1[, 390:(390+k)], 1, function(row) {
      non_none_values <- row[row != 'none' & row != 'energyefficiency']
      length(unique(non_none_values)) < 2
    }), ]
    selected_rows2 <- selected_rows2[apply(selected_rows2[, 390:(390+k)], 1, function(row) {
      non_none_values <- row[row != 'none' & row != 'energyefficiency']
      length(unique(non_none_values)) < 3
    }), ]
    if(k<=20){
      selected_rows3 <- selected_rows3[apply(selected_rows3[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 2
      }), ]
      selected_rows4 <- selected_rows4[apply(selected_rows4[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 3
      }), ]
    }else{
      selected_rows3 <- selected_rows3[apply(selected_rows3[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 3
      }), ]
      selected_rows4 <- selected_rows4[apply(selected_rows4[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 4
      }), ] 
    }
    selected_rows <- rbind(selected_rows1,selected_rows2,selected_rows3,selected_rows4)
    combined_rows <- rbind(bb2, selected_rows)
    combined_unique_rows <- unique(combined_rows)
    b = combined_unique_rows
    #b[which(b$Refinery=='Jurong Island I'),]
    if (length(b$X) == 0){aaa = mydata} else{
      for (c in 1:length(b$Refinery)){
        #b[c,]$Final.Type
        #c=7,k=5
        # Define the dataset f
        g <- as.vector(unlist(b[c,391:(390+k)]))
        f <- unique(g)
        f <- f[f != "none"]
        #uncertainty of mitigation potential
        
        UNpa1 = 0.16
        UNpa2 = 0.145849923
        UNpa3 = 0.050329886
        UNpa4 = 0.05692758 
        UNpa5 = 0.85
        UNpa6 = 0.87
        UNpa7 = 0.90
        UNpa8 = 0.99
        UNpa9 = 0.95
        UNpa10 = 1
        UNpa1X = 0.486
        UNpa11 = 30.8
        UNpa12 = 3.95
        UNpa13 = 15.6
        UNpa14 = 15.45
        UNpaFuel1 = 0.0673
        UNpaFuel2 = 0.05631
        EFC = (b[c,230]-b[c,2020])*UNpa1+b[c,2020]*UNpa2+(UNpa3+UNpa4)*(b[c,231]+b[c,232])
        #生物原油的减排量
        BC = b[c,3042]
        
        if (any(grepl("energyefficiency", g))) {
          #熔炉和锅炉的减排量
          PCFB = (b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa5-(b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa5*(3.85*UNpaFuel1+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
          OCFB = (b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa6-(b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa6*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
          #FCC的减排量
          PCF = b[c,232]*(1-UNpa3-UNpa4)*UNpa7-b[c,232]*(1-UNpa3-UNpa4)*UNpa7*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
          OCF = b[c,232]*(1-UNpa3-UNpa4)*UNpa8-b[c,232]*(1-UNpa3-UNpa4)*UNpa8*(0.01*UNpaFuel1+0.37*3.6*0.3283*b[c,288+k]/b[c,288])-b[c,234]*3*(0.07*UNpaFuel1+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
          #SMR的减排量
          ESMRCCS = b[c,231]*(1-UNpa3-UNpa4)*UNpa1X+b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
          BG = b[c,231]*(1-UNpa3-UNpa4)-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*UNpaFuel2*b[c,233]
          SPV = b[c,231]*(1-UNpa3-UNpa4)*UNpa10
          SMRCCS = b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        } else {
          #熔炉和锅炉的减排量
          PCFB = b[c,230]*UNpa5-b[c,230]*UNpa5*(3.85*UNpaFuel1+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
          OCFB = b[c,230]*UNpa6-b[c,230]*UNpa6*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
          #FCC的减排量
          PCF = b[c,232]*UNpa7-b[c,232]*UNpa7*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
          OCF = b[c,232]*UNpa8-b[c,232]*UNpa8*(0.01*UNpaFuel1+0.37*3.6*0.3283*b[c,288+k]/b[c,288])+b[c,234]*3*(0.07*UNpaFuel1+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
          #SMR的减排量
          ESMRCCS = b[c,231]*UNpa1X+b[c,231]*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
          BG = b[c,231]-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*UNpaFuel2*b[c,233]
          SPV = b[c,231]*UNpa10
          SMRCCS = b[c,231]*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        }
        #PCS = b[c,231]*0.05+b[c,231]*0.95*(5.97*(1.07564*0.05631+0.00536*0.3283*b[c,288+k]/b[c,288])+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        #uncertainty of economic costs
        CEFC = ((b[c,230]-b[c,2020])*UNpa1*UNpa11+b[c,2020]*UNpa2*UNpa12+(UNpa3*UNpa13+UNpa4*UNpa14)*(b[c,231]+b[c,232]))/1000/1.03^k#后续更改
        
        Ee = mydata2[k,4]
        Ii = mydata2[50+k,4]
        Jj = mydata2[100+k,4]
        Hh = mydata2[150+k,4]
        Gg = mydata2[200+k,4]
        Jjj = mydata2[250+k,4]
        Kk = mydata2[300+k,4]
        Ll = mydata2[350+k,4]
        Mm = mydata2[400+k,4]
        Nn = mydata2[450+k,4]
        
        #生物原油的减排成本
        CBC = Ee-b[c,3042+k]#后续更改
        #熔炉和锅炉的减排成本
        CPCFB = Ii*PCFB
        COCFB = Jj*OCFB
        #熔炉和锅炉的减排成本
        CPCF = Hh*PCF
        COCF = Gg*OCF
        #CPCS = b[c,640+k]
        CESMRCCS = (Nn-Mm)*b[c,233]+Jjj*SMRCCS
        CBG = (Kk-Mm)*b[c,233]
        CSPV = (Ll-Mm)*b[c,233]
        #能源效率提升技术的每kgCO2减排成本
        ACEFC = CEFC/EFC
        #生物原油的每kgCO2减排成本
        ACBC = CBC/BC
        #熔炉和锅炉的每kgCO2减排成本
        ACPCFB = Ii
        ACOCFB = Jj
        #FCC的每kgCO2减排成本
        ACPCF = Hh
        ACOCF = Gg
        #CPCS = b[c,640+k]
        #加氢装置的每kgCO2减排成本
        ACESMRCCS = ((Nn-Mm)*b[c,233]+Jjj*SMRCCS)/ESMRCCS
        ACBG = CBG/BG
        ACSPV = CSPV/SPV
        #CBG = b[c,690+k]*b[c,233]/(b[c,231]-g)+100000000
        #CSPV = b[c,740+k]*b[c,233]/(b[c,231]-jj)+100000000
        
        # Define the datasets
        energyefficiency = c('energyefficiency',CEFC,EFC,0,ACEFC,50)
        biocrude = c('biocrude',CBC,BC,51,ACBC,50)
        postcombustionatutilities = c('postcombustionatutilities',CPCFB,PCFB,102,ACPCFB,30)
        oxycombustionatutilities = c('oxycombustionatutilities',COCFB,OCFB,153,ACOCFB,30)
        postcombustionatFCC = c('postcombustionatFCC',CPCF,PCF,204,ACPCF,30)
        oxycombustionatFCC = c('oxycombustionatFCC',COCF,OCF,255,ACOCF,30)
        eSMRpostcombustionatSMR = c('eSMRpostcombustionatSMR',CESMRCCS,ESMRCCS,306,ACESMRCCS,25)
        biomassgasification = c('biomassgasification',CBG,BG,357,ACBG,40)
        PV = c('PV',CSPV,SPV,408,ACSPV,40)
        dataseta <- data.frame(energyefficiency)
        datasetb <- data.frame(biocrude)
        if(k<=10){datasetc <- data.frame(oxycombustionatutilities)}else{datasetc <- data.frame(postcombustionatutilities, oxycombustionatutilities)}
        datasetd <- data.frame(postcombustionatFCC, oxycombustionatFCC)
        if(k<=10){datasete <- data.frame(eSMRpostcombustionatSMR, biomassgasification)}else{datasete <- data.frame(eSMRpostcombustionatSMR, biomassgasification, PV)}
        datasetc1 <- data.frame(postcombustionatutilities, oxycombustionatutilities)
        datasete1 <- data.frame(eSMRpostcombustionatSMR,biomassgasification,PV)
        # List of datasetsunique(mydata[,8])
        if(b[c,8]=="Hydroskimming"|b[c,8]=="Medium (GO-HC)"|b[c,8]=="Mediumn (FCC&GO-HC)"|b[c,8]=="Medium (FCC)"){
          if(b[c,232]!=0&b[c,226]<=2050&k<=5){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          }else if(b[c,232]!=0&b[c,226]>2050&k<=10){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]<=2050&k<=5){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]>2050&k<=10){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]<=2050&k>5){
            datasets <- list(datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]>2050&k>10){
            datasets <- list(datasetc = datasetc, datasete = datasete)
          }else{
            datasets <- list(datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          }
        }else{
          if(k<=20){
            if(b[c,232]!=0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]!=0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k>5){
              datasets <- list(datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k>10){
              datasets <- list(datasetc = datasetc, datasete = datasete)
            }else{
              datasets <- list(datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            } 
          }else{
            if(b[c,232]!=0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]!=0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k>5){
              datasets <- list(datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k>10){
              datasets <- list(datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else{
              datasets <- list(datasetb = datasetb, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            } 
          } 
        }
        datasets1 <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc1, datasetd = datasetd, datasete = datasete1)
        non_none_elements <- g[g != "none"]
        positions <- which(g != "none")
        收集 = data.frame(Element = non_none_elements, Position = positions)
        library(dplyr)
        extracted_list <- lapply(datasets1, function(df) df[, names(df) %in% 收集$Element, drop = FALSE])
        年份 <- data.frame(
          Element = unlist(bind_cols(extracted_list)[1,]),
          Year = unlist(bind_cols(extracted_list)[6,])
        )
        if(length(年份)==0){result=c()}else{
          colnames(年份) = c("Element","Year")
          merged_data <- merge(收集, 年份, by = "Element")
          result <- merged_data[(k-merged_data$Position+1) > as.numeric(merged_data$Year), ]}
        # Remove datasets that contain any elements from f
        filtered_datasets <- Filter(function(df) {!any(colnames(df) %in% f)}, datasets)
        if(length(f)==0){
          if(b[c,226]<=2050&k<=5){
            #统计技术
            mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }else if(b[c,226]>2050&k<=10){
            #统计技术
            mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k] 
          }else{
            # 找到每个dataset的第三行值
            third_row_values <- sapply(filtered_datasets, function(x) {
              if (is.data.frame(x)) {
                return(max(as.numeric(x[3,]), na.rm = TRUE))
              } else {
                return(as.numeric(x[3]))
              }
            })
            # 找到第三行中最大值对应的dataset
            max_third_row_dataset <- names(which.max(third_row_values))
            # 提取该dataset
            selected_dataset <- filtered_datasets[[max_third_row_dataset]]
            # 找到第五行值最小的列
            min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
            min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
            #统计技术
            mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }
          #计算总减排量
          mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                          mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                          +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
          #计算总成本
          mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
            mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
            +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
        }else if(
          length(unlist(result[1]))!=0
        ){
          g[unlist(result[2])]="none"
          f <- unique(g)
          f <- f[f != "none"]
          technology = c()
          for (i in 1:length(f)) {
            #i=1
            # Find datasets containing 'biocrude'
            biocrude_columns <- lapply(datasets1, function(df) {
              if (any(grepl(f[i], df))) {
                return(df[, grepl(f[i], df)])
              }
              return(NULL)
            })
            
            # Filter out NULL elements
            columns <- Filter(Negate(is.null), biocrude_columns)
            
            # Display the datasets containing 'biocrude'
            second_elements <- lapply(columns, function(df) df[2])
            columns = c(unlist(columns),which(g==lapply(columns, function(df) df[1])))
            columns[2:7] <- lapply(columns[2:7], as.numeric)
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            if(columns[1]=='biocrude'){
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }else{
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }
            technology = rbind(technology, columns)
          }
          colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
          target_dataset <- datasets1[[which(sapply(datasets1, function(df) result[1,1] %in% colnames(df)))]]
          # 提取第五行，并将其转换为数值类型，排除列名行
          fifth_row <- as.numeric(target_dataset[5, ])
          # 找到第五行中数值最小的那列的索引
          min_column_index <- which.min(fifth_row)
          # 提取该列
          min_column_extracted <- target_dataset[, min_column_index, drop=FALSE]
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算总减排量
          mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                          mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                          +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
          #计算总成本
          mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
            mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
            +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
        }else{
          #找到已经使用的技术
          technology = c()
          for (i in 1:length(f)) {
            #i=1
            # Find datasets containing 'biocrude'
            biocrude_columns <- lapply(datasets1, function(df) {
              if (any(grepl(f[i], df))) {
                return(df[, grepl(f[i], df)])
              }
              return(NULL)
            })
            
            # Filter out NULL elements
            columns <- Filter(Negate(is.null), biocrude_columns)
            
            # Display the datasets containing 'biocrude'
            second_elements <- lapply(columns, function(df) df[2])
            columns = c(unlist(columns),which(g==lapply(columns, function(df) df[1])))
            columns[2:7] <- lapply(columns[2:7], as.numeric)
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            head(mydata[which(mydata$Refinery == b[c,2]),176:180])
            #计算成本
            if(columns[1]=='biocrude'){
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }else{
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }
            technology = rbind(technology, columns)
          }
          colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
          #,"所在技术部署位置"
          # 找到每个dataset的第三行值
          third_row_values <- sapply(filtered_datasets, function(x) {
            if (is.data.frame(x)) {
              return(max(as.numeric(x[3,]), na.rm = TRUE))
            } else {
              return(as.numeric(x[3]))
            }
          })
          # 找到第三行中最大值对应的dataset
          max_third_row_dataset <- names(which.max(third_row_values))
          # 提取该dataset
          selected_dataset <- filtered_datasets[[max_third_row_dataset]]
          # 找到第五行值最小的列
          min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
          min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算总减排量
          mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                          mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                          +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
          #计算总成本
          mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
            mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
            +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
        }
      }
    }
    if(length(b$X)==0){aaa=mydata}else{aaa = mydata[-b$X,]}
    X = aaa[which(aaa[,125+k] > 0),]
    for (x in 1:length(X$Refinery)) {
      #x=1
      if (mydata[which(mydata$Refinery == X[x,2]),12] == 2020+k){
        #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
        #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
        #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
        #总减排成本
        mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = 0
        #减排量
        mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = 0
        #计算总减排量
        mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
      }else{
        #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
        #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
        #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
        #总减排成本(aaa[which(aaa$Refinery == X[x,2]),2073+k]-aaa[which(aaa$Refinery == X[x,2]),3042+k])
        if(k==1){
          mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = aaa[which(aaa$Refinery == X[x,2]),2124-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = aaa[which(aaa$Refinery == X[x,2]),2175-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = aaa[which(aaa$Refinery == X[x,2]),2226-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = aaa[which(aaa$Refinery == X[x,2]),2277-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = aaa[which(aaa$Refinery == X[x,2]),2328-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = aaa[which(aaa$Refinery == X[x,2]),2379-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = aaa[which(aaa$Refinery == X[x,2]),2430-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = aaa[which(aaa$Refinery == X[x,2]),2481-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = aaa[which(aaa$Refinery == X[x,2]),2532-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          #减排量
          mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = aaa[which(aaa$Refinery == X[x,2]),2583-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = aaa[which(aaa$Refinery == X[x,2]),2634-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = aaa[which(aaa$Refinery == X[x,2]),2685-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = aaa[which(aaa$Refinery == X[x,2]),2736-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = aaa[which(aaa$Refinery == X[x,2]),2787-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = aaa[which(aaa$Refinery == X[x,2]),2838-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = aaa[which(aaa$Refinery == X[x,2]),2889-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = aaa[which(aaa$Refinery == X[x,2]),2940-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = aaa[which(aaa$Refinery == X[x,2]),2991-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        }else{
          mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = aaa[which(aaa$Refinery == X[x,2]),2124-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = aaa[which(aaa$Refinery == X[x,2]),2175-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]*
            (aaa[which(aaa$Refinery == X[x,2]),2073+k]-aaa[which(aaa$Refinery == X[x,2]),3042+k])/(aaa[which(aaa$Refinery == X[x,2]),2072+k]-aaa[which(aaa$Refinery == X[x,2]),3041+k])
          mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = aaa[which(aaa$Refinery == X[x,2]),2226-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = aaa[which(aaa$Refinery == X[x,2]),2277-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = aaa[which(aaa$Refinery == X[x,2]),2328-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = aaa[which(aaa$Refinery == X[x,2]),2379-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = aaa[which(aaa$Refinery == X[x,2]),2430-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = aaa[which(aaa$Refinery == X[x,2]),2481-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = aaa[which(aaa$Refinery == X[x,2]),2532-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          #减排量
          mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = aaa[which(aaa$Refinery == X[x,2]),2583-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = aaa[which(aaa$Refinery == X[x,2]),2634-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = aaa[which(aaa$Refinery == X[x,2]),2685-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = aaa[which(aaa$Refinery == X[x,2]),2736-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = aaa[which(aaa$Refinery == X[x,2]),2787-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = aaa[which(aaa$Refinery == X[x,2]),2838-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = aaa[which(aaa$Refinery == X[x,2]),2889-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = aaa[which(aaa$Refinery == X[x,2]),2940-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = aaa[which(aaa$Refinery == X[x,2]),2991-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        }
        #计算总减排量
        mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
      }
    }
  }
  kkkk = sample(1:10000000000,1)
  write.csv(mydata, paste("D:/refinery cost/Sensitivity of ealy biorefinery scenario for emissions/","AnnouncedPledgesScenario",kkkk,".csv",sep=""))
}
# Set folder path
folder_path <- "D:/refinery cost/Sensitivity of ealy biorefinery scenario for emissions"

# Loop until the number of files reaches 10000.
while (TRUE) {
  # Get the number of files in the folder
  file_list <- list.files(folder_path)
  file_count <- length(file_list)
  
  if (file_count < 10000) {
    result <- tryCatch({
      # Code that may cause errors
      parLapply(cl,1:XX,func)#######You can set it based on the number of cores on your computer.
    }, error = function(e) {
      # Actions to perform when an error occurs
      cat("An error occurred: ", conditionMessage(e), "\n")
      # Here you can add your desired error handling logic, or choose to skip it.
      z <- NA  # Assign an appropriate value to skip the error
    })
    cat("File count is less than 10000. Continuing with code execution...\n")
    # Continue running other operations
  } else {
    # Exit the loop when the number of files reaches 10,000.
    cat("File count is now 10000. Exiting the loop...\n")
    break
  }
}

#For retrofitting period
library(parallel)
library(triangle)
detectCores(logical=F)
cl<-makeCluster( )#######You can set it based on the number of cores on your computer.
func<-function(x){
  library(triangle)
  mydata = read.csv('D:/refinery cost/Announced Pledges Scenario.csv', sep=",", header=TRUE, na.strings = "")
  mydata1 = read.csv('D:/refinery cost/Uncertainty of emissions.csv', sep=",", header=TRUE, na.strings = "")
  mydata2 = read.csv('D:/refinery cost/Uncertainty of economic cost.csv', sep=",", header=TRUE, na.strings = "")
  
  
  #####uncertainty of retrofitting windows and periods
  mydata$Low.carbon.window <- mapply(
    function(min, max, mode) rtriangle(1, a = min, b = max, c = mode),
    (mydata$Low.carbon.window - mydata$Low.carbon.window * 0.3),  # min
    (mydata$Low.carbon.window + mydata$Low.carbon.window * 0.3),  # max
    mydata$Low.carbon.window                                             # mode
  )
  
  mydata$Low.carbon.retrofit <- mapply(
    function(min, max, mode) rtriangle(1, a = min, b = max, c = mode),
    (mydata$Low.carbon.retrofit - mydata$Low.carbon.retrofit * 0.3),  # min
    (mydata$Low.carbon.retrofit + mydata$Low.carbon.retrofit * 0.3),  # max
    mydata$Low.carbon.retrofit                                             # mode
  )
  options(warn = -1)
  mydata[is.na(mydata)] <- 0
  for (k in 1:50) {
    #k=21
    aa = mydata[which(mydata$Start.Year <= 2020+k),]
    thresholds <- aa[, 1866]  # 保存第 1866 列的值
    #确保最后一个改造周期无改造技术
    a <- suppressWarnings(aa[mapply(function(row, threshold) sum(row != 0) > threshold, 
                                    split(aa[, (125+k):175], row(aa)), thresholds), ])
    bb = a[which((k+2020-a$Start.Year-a$Low.carbon.window)>=0),]
    which(bb$Refinery=="Mumbai II")
    #bb1 = bb
    #bb1 <- bb[apply(bb[, 390:(390+k)], 1, function(row) {
    # 过滤掉 'none' 的值
    #  non_none_values <- row[row != 'none']
    
    # 获取不重复的非 'none' 值，并检查是否不超过 5 个
    #  length(unique(non_none_values)) < 5
    #}), ]
    # Define the column range
    cols_to_check <- 390:(390 + k)
    # Apply the function to each column
    #清除掉bb中非none值中重复的最前面的值
    if(length(bb$X)==0){bb = bb}else{
      bb[, cols_to_check] <- t(apply(bb[, cols_to_check], 1, function(row) {
        # Identify non-'none' values and their last occurrences
        non_none_values <- row[row != 'none']
        last_occurrences <- rev(duplicated(rev(non_none_values)))
        
        # Set earlier duplicates to 'none'
        row[row != 'none'][last_occurrences] <- 'none'
        return(row)
      }))
    }
    #选取bb中生命周期结束的设备，并进行改造
    filter_rows <- function(row) {
      for (col_index in 390:(390 + k)) {
        if (row[col_index] %in% c('biomassgasification')) {
          if ((k - (col_index - 390)) >= 40) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('PV')) {
          if ((k - (col_index - 390)) >= 40) {
            return(TRUE)
          }
        } else if (row[col_index] == 'eSMRpostcombustionatSMR') {
          if ((k - (col_index - 390)) >= 25) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('postcombustionatutilities')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('oxycombustionatutilities')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('postcombustionatFCC')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('oxycombustionatFCC')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('energyefficiency')) {
          if ((k - (col_index - 390)) > 50) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('biocrude')) {
          if ((k - (col_index - 390)) > 50) {
            return(TRUE)
          }
        }
      }
      return(FALSE)
    }
    bb2 <- bb[apply(bb, 1, filter_rows), ]
    cols <- 390:(390 + k)
    
    bb2 <- bb2[!apply(bb2[, cols], 1, function(row) {
      any(row == "PV") && any(row == "eSMRpostcombustionatSMR")
    }), ]
    #bb3 <- bb1[apply(bb1, 1, filter_rows), ]
    #bb2[,390:(390+k)] = bb3[,390:(390+k)]
    #选取按照周期本应进行改造的设备
    # Define the range of columns (390 to 390 + k)
    col_range <- 390:(390 + k)
    # Find the last non-"none" column position for each row within the specified column range
    last_non_none_positions <- apply(bb[, col_range], 1, function(row) {
      # Get positions of non-"none" values
      non_none_positions <- which(row != "none")
      
      # Return the maximum position if any non-"none" values exist; otherwise return NA
      if (length(non_none_positions) > 0) {
        return(max(non_none_positions))
      } else {
        return(-10000)
      }
    })
    # Calculate the condition (k - last_non_none_position > column 1866 value)
    condition <- (k - (last_non_none_positions-1)) > (bb[, 1866]-5)
    
    # Select the rows where the condition is TRUE and last_non_none_positions is not NAb[c,8]=="Hydroskimming"|b[c,8]=="Medium (GO-HC)"|b[c,8]=="Mediumn (FCC&GO-HC)"|b[c,8]=="Medium (FCC)"
    selected_rows <- bb[condition, ]
    head(mydata$退役次序)
    selected_rows11 <- selected_rows[which(selected_rows$退役次序==1|selected_rows$退役次序==2),]
    selected_rows22 <- selected_rows[which(selected_rows$退役次序==3),]
    selected_rows1 <- selected_rows11[which(selected_rows11$FCC..kg.bbl.==0),]
    selected_rows2 <- selected_rows11[which(selected_rows11$FCC..kg.bbl.!=0),]
    selected_rows3 <- selected_rows22[which(selected_rows22$FCC..kg.bbl.==0),]
    selected_rows4 <- selected_rows22[which(selected_rows22$FCC..kg.bbl.!=0),]
    which(selected_rows4$Refinery=="Mumbai II")
    # 过滤掉 'none' 的值
    # 获取不重复的非 'none' 值，并检查是否不超过 5 个
    selected_rows1 <- selected_rows1[apply(selected_rows1[, 390:(390+k)], 1, function(row) {
      non_none_values <- row[row != 'none' & row != 'energyefficiency']
      length(unique(non_none_values)) < 2
    }), ]
    selected_rows2 <- selected_rows2[apply(selected_rows2[, 390:(390+k)], 1, function(row) {
      non_none_values <- row[row != 'none' & row != 'energyefficiency']
      length(unique(non_none_values)) < 3
    }), ]
    if(k<=20){
      selected_rows3 <- selected_rows3[apply(selected_rows3[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 2
      }), ]
      selected_rows4 <- selected_rows4[apply(selected_rows4[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 3
      }), ]
    }else{
      selected_rows3 <- selected_rows3[apply(selected_rows3[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 3
      }), ]
      selected_rows4 <- selected_rows4[apply(selected_rows4[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 4
      }), ] 
    }
    selected_rows <- rbind(selected_rows1,selected_rows2,selected_rows3,selected_rows4)
    combined_rows <- rbind(bb2, selected_rows)
    combined_unique_rows <- unique(combined_rows)
    b = combined_unique_rows
    #b[which(b$Refinery=='Jurong Island I'),]
    if (length(b$X) == 0){aaa = mydata} else{
      for (c in 1:length(b$Refinery)){
        #b[c,]$Final.Type
        #c=7,k=5
        # Define the dataset f
        g <- as.vector(unlist(b[c,391:(390+k)]))
        f <- unique(g)
        f <- f[f != "none"]
        #uncertainty of mitigation potential
        
        UNpa1 = 0.16
        UNpa2 = 0.145849923
        UNpa3 = 0.050329886
        UNpa4 = 0.05692758 
        UNpa5 = 0.85
        UNpa6 = 0.87
        UNpa7 = 0.90
        UNpa8 = 0.99
        UNpa9 = 0.95
        UNpa10 = 1
        UNpa1X = 0.486
        UNpa11 = 30.8
        UNpa12 = 3.95
        UNpa13 = 15.6
        UNpa14 = 15.45
        UNpaFuel1 = 0.0673
        UNpaFuel2 = 0.05631
        EFC = (b[c,230]-b[c,2020])*UNpa1+b[c,2020]*UNpa2+(UNpa3+UNpa4)*(b[c,231]+b[c,232])
        #生物原油的减排量
        BC = b[c,3042]
        
        if (any(grepl("energyefficiency", g))) {
          #熔炉和锅炉的减排量
          PCFB = (b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa5-(b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa5*(3.85*UNpaFuel1+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
          OCFB = (b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa6-(b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa6*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
          #FCC的减排量
          PCF = b[c,232]*(1-UNpa3-UNpa4)*UNpa7-b[c,232]*(1-UNpa3-UNpa4)*UNpa7*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
          OCF = b[c,232]*(1-UNpa3-UNpa4)*UNpa8-b[c,232]*(1-UNpa3-UNpa4)*UNpa8*(0.01*UNpaFuel1+0.37*3.6*0.3283*b[c,288+k]/b[c,288])-b[c,234]*3*(0.07*UNpaFuel1+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
          #SMR的减排量
          ESMRCCS = b[c,231]*(1-UNpa3-UNpa4)*UNpa1X+b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
          BG = b[c,231]*(1-UNpa3-UNpa4)-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*UNpaFuel2*b[c,233]
          SPV = b[c,231]*(1-UNpa3-UNpa4)*UNpa10
          SMRCCS = b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        } else {
          #熔炉和锅炉的减排量
          PCFB = b[c,230]*UNpa5-b[c,230]*UNpa5*(3.85*UNpaFuel1+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
          OCFB = b[c,230]*UNpa6-b[c,230]*UNpa6*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
          #FCC的减排量
          PCF = b[c,232]*UNpa7-b[c,232]*UNpa7*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
          OCF = b[c,232]*UNpa8-b[c,232]*UNpa8*(0.01*UNpaFuel1+0.37*3.6*0.3283*b[c,288+k]/b[c,288])+b[c,234]*3*(0.07*UNpaFuel1+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
          #SMR的减排量
          ESMRCCS = b[c,231]*UNpa1X+b[c,231]*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
          BG = b[c,231]-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*UNpaFuel2*b[c,233]
          SPV = b[c,231]*UNpa10
          SMRCCS = b[c,231]*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        }
        #PCS = b[c,231]*0.05+b[c,231]*0.95*(5.97*(1.07564*0.05631+0.00536*0.3283*b[c,288+k]/b[c,288])+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        #uncertainty of economic costs
        CEFC = ((b[c,230]-b[c,2020])*UNpa1*UNpa11+b[c,2020]*UNpa2*UNpa12+(UNpa3*UNpa13+UNpa4*UNpa14)*(b[c,231]+b[c,232]))/1000/1.03^k#后续更改
        
        Ee = mydata2[k,4]
        Ii = mydata2[50+k,4]
        Jj = mydata2[100+k,4]
        Hh = mydata2[150+k,4]
        Gg = mydata2[200+k,4]
        Jjj = mydata2[250+k,4]
        Kk = mydata2[300+k,4]
        Ll = mydata2[350+k,4]
        Mm = mydata2[400+k,4]
        Nn = mydata2[450+k,4]
        
        #生物原油的减排成本
        CBC = Ee-b[c,3042+k]#后续更改
        #熔炉和锅炉的减排成本
        CPCFB = Ii*PCFB
        COCFB = Jj*OCFB
        #熔炉和锅炉的减排成本
        CPCF = Hh*PCF
        COCF = Gg*OCF
        #CPCS = b[c,640+k]
        CESMRCCS = (Nn-Mm)*b[c,233]+Jjj*SMRCCS
        CBG = (Kk-Mm)*b[c,233]
        CSPV = (Ll-Mm)*b[c,233]
        #能源效率提升技术的每kgCO2减排成本
        ACEFC = CEFC/EFC
        #生物原油的每kgCO2减排成本
        ACBC = CBC/BC
        #熔炉和锅炉的每kgCO2减排成本
        ACPCFB = Ii
        ACOCFB = Jj
        #FCC的每kgCO2减排成本
        ACPCF = Hh
        ACOCF = Gg
        #CPCS = b[c,640+k]
        #加氢装置的每kgCO2减排成本
        ACESMRCCS = ((Nn-Mm)*b[c,233]+Jjj*SMRCCS)/ESMRCCS
        ACBG = CBG/BG
        ACSPV = CSPV/SPV
        #CBG = b[c,690+k]*b[c,233]/(b[c,231]-g)+100000000
        #CSPV = b[c,740+k]*b[c,233]/(b[c,231]-jj)+100000000
        
        # Define the datasets
        energyefficiency = c('energyefficiency',CEFC,EFC,0,ACEFC,50)
        biocrude = c('biocrude',CBC,BC,51,ACBC,50)
        postcombustionatutilities = c('postcombustionatutilities',CPCFB,PCFB,102,ACPCFB,30)
        oxycombustionatutilities = c('oxycombustionatutilities',COCFB,OCFB,153,ACOCFB,30)
        postcombustionatFCC = c('postcombustionatFCC',CPCF,PCF,204,ACPCF,30)
        oxycombustionatFCC = c('oxycombustionatFCC',COCF,OCF,255,ACOCF,30)
        eSMRpostcombustionatSMR = c('eSMRpostcombustionatSMR',CESMRCCS,ESMRCCS,306,ACESMRCCS,25)
        biomassgasification = c('biomassgasification',CBG,BG,357,ACBG,40)
        PV = c('PV',CSPV,SPV,408,ACSPV,40)
        dataseta <- data.frame(energyefficiency)
        datasetb <- data.frame(biocrude)
        if(k<=10){datasetc <- data.frame(oxycombustionatutilities)}else{datasetc <- data.frame(postcombustionatutilities, oxycombustionatutilities)}
        datasetd <- data.frame(postcombustionatFCC, oxycombustionatFCC)
        if(k<=10){datasete <- data.frame(eSMRpostcombustionatSMR, biomassgasification)}else{datasete <- data.frame(eSMRpostcombustionatSMR, biomassgasification, PV)}
        datasetc1 <- data.frame(postcombustionatutilities, oxycombustionatutilities)
        datasete1 <- data.frame(eSMRpostcombustionatSMR,biomassgasification,PV)
        # List of datasetsunique(mydata[,8])
        if(b[c,8]=="Hydroskimming"|b[c,8]=="Medium (GO-HC)"|b[c,8]=="Mediumn (FCC&GO-HC)"|b[c,8]=="Medium (FCC)"){
          if(b[c,232]!=0&b[c,226]<=2050&k<=5){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          }else if(b[c,232]!=0&b[c,226]>2050&k<=10){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]<=2050&k<=5){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]>2050&k<=10){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]<=2050&k>5){
            datasets <- list(datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]>2050&k>10){
            datasets <- list(datasetc = datasetc, datasete = datasete)
          }else{
            datasets <- list(datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          }
        }else{
          if(k<=20){
            if(b[c,232]!=0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]!=0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k>5){
              datasets <- list(datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k>10){
              datasets <- list(datasetc = datasetc, datasete = datasete)
            }else{
              datasets <- list(datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            } 
          }else{
            if(b[c,232]!=0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]!=0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k>5){
              datasets <- list(datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k>10){
              datasets <- list(datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else{
              datasets <- list(datasetb = datasetb, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            } 
          } 
        }
        datasets1 <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc1, datasetd = datasetd, datasete = datasete1)
        non_none_elements <- g[g != "none"]
        positions <- which(g != "none")
        收集 = data.frame(Element = non_none_elements, Position = positions)
        library(dplyr)
        extracted_list <- lapply(datasets1, function(df) df[, names(df) %in% 收集$Element, drop = FALSE])
        年份 <- data.frame(
          Element = unlist(bind_cols(extracted_list)[1,]),
          Year = unlist(bind_cols(extracted_list)[6,])
        )
        if(length(年份)==0){result=c()}else{
          colnames(年份) = c("Element","Year")
          merged_data <- merge(收集, 年份, by = "Element")
          result <- merged_data[(k-merged_data$Position+1) > as.numeric(merged_data$Year), ]}
        # Remove datasets that contain any elements from f
        filtered_datasets <- Filter(function(df) {!any(colnames(df) %in% f)}, datasets)
        if(length(f)==0){
          if(b[c,226]<=2050&k<=5){
            #统计技术
            mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }else if(b[c,226]>2050&k<=10){
            #统计技术
            mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k] 
          }else{
            # 找到每个dataset的第三行值
            third_row_values <- sapply(filtered_datasets, function(x) {
              if (is.data.frame(x)) {
                return(max(as.numeric(x[3,]), na.rm = TRUE))
              } else {
                return(as.numeric(x[3]))
              }
            })
            # 找到第三行中最大值对应的dataset
            max_third_row_dataset <- names(which.max(third_row_values))
            # 提取该dataset
            selected_dataset <- filtered_datasets[[max_third_row_dataset]]
            # 找到第五行值最小的列
            min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
            min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
            #统计技术
            mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }
          #计算总减排量
          mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                          mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                          +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
          #计算总成本
          mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
            mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
            +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
        }else if(
          length(unlist(result[1]))!=0
        ){
          g[unlist(result[2])]="none"
          f <- unique(g)
          f <- f[f != "none"]
          technology = c()
          for (i in 1:length(f)) {
            #i=1
            # Find datasets containing 'biocrude'
            biocrude_columns <- lapply(datasets1, function(df) {
              if (any(grepl(f[i], df))) {
                return(df[, grepl(f[i], df)])
              }
              return(NULL)
            })
            
            # Filter out NULL elements
            columns <- Filter(Negate(is.null), biocrude_columns)
            
            # Display the datasets containing 'biocrude'
            second_elements <- lapply(columns, function(df) df[2])
            columns = c(unlist(columns),which(g==lapply(columns, function(df) df[1])))
            columns[2:7] <- lapply(columns[2:7], as.numeric)
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            if(columns[1]=='biocrude'){
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }else{
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }
            technology = rbind(technology, columns)
          }
          colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
          target_dataset <- datasets1[[which(sapply(datasets1, function(df) result[1,1] %in% colnames(df)))]]
          # 提取第五行，并将其转换为数值类型，排除列名行
          fifth_row <- as.numeric(target_dataset[5, ])
          # 找到第五行中数值最小的那列的索引
          min_column_index <- which.min(fifth_row)
          # 提取该列
          min_column_extracted <- target_dataset[, min_column_index, drop=FALSE]
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算总减排量
          mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                          mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                          +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
          #计算总成本
          mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
            mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
            +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
        }else{
          #找到已经使用的技术
          technology = c()
          for (i in 1:length(f)) {
            #i=1
            # Find datasets containing 'biocrude'
            biocrude_columns <- lapply(datasets1, function(df) {
              if (any(grepl(f[i], df))) {
                return(df[, grepl(f[i], df)])
              }
              return(NULL)
            })
            
            # Filter out NULL elements
            columns <- Filter(Negate(is.null), biocrude_columns)
            
            # Display the datasets containing 'biocrude'
            second_elements <- lapply(columns, function(df) df[2])
            columns = c(unlist(columns),which(g==lapply(columns, function(df) df[1])))
            columns[2:7] <- lapply(columns[2:7], as.numeric)
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            head(mydata[which(mydata$Refinery == b[c,2]),176:180])
            #计算成本
            if(columns[1]=='biocrude'){
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }else{
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }
            technology = rbind(technology, columns)
          }
          colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
          #,"所在技术部署位置"
          # 找到每个dataset的第三行值
          third_row_values <- sapply(filtered_datasets, function(x) {
            if (is.data.frame(x)) {
              return(max(as.numeric(x[3,]), na.rm = TRUE))
            } else {
              return(as.numeric(x[3]))
            }
          })
          # 找到第三行中最大值对应的dataset
          max_third_row_dataset <- names(which.max(third_row_values))
          # 提取该dataset
          selected_dataset <- filtered_datasets[[max_third_row_dataset]]
          # 找到第五行值最小的列
          min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
          min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算总减排量
          mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                          mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                          +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
          #计算总成本
          mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
            mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
            +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
        }
      }
    }
    if(length(b$X)==0){aaa=mydata}else{aaa = mydata[-b$X,]}
    X = aaa[which(aaa[,125+k] > 0),]
    for (x in 1:length(X$Refinery)) {
      #x=1
      if (mydata[which(mydata$Refinery == X[x,2]),12] == 2020+k){
        #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
        #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
        #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
        #总减排成本
        mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = 0
        #减排量
        mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = 0
        #计算总减排量
        mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
      }else{
        #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
        #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
        #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
        #总减排成本(aaa[which(aaa$Refinery == X[x,2]),2073+k]-aaa[which(aaa$Refinery == X[x,2]),3042+k])
        if(k==1){
          mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = aaa[which(aaa$Refinery == X[x,2]),2124-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = aaa[which(aaa$Refinery == X[x,2]),2175-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = aaa[which(aaa$Refinery == X[x,2]),2226-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = aaa[which(aaa$Refinery == X[x,2]),2277-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = aaa[which(aaa$Refinery == X[x,2]),2328-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = aaa[which(aaa$Refinery == X[x,2]),2379-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = aaa[which(aaa$Refinery == X[x,2]),2430-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = aaa[which(aaa$Refinery == X[x,2]),2481-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = aaa[which(aaa$Refinery == X[x,2]),2532-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          #减排量
          mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = aaa[which(aaa$Refinery == X[x,2]),2583-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = aaa[which(aaa$Refinery == X[x,2]),2634-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = aaa[which(aaa$Refinery == X[x,2]),2685-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = aaa[which(aaa$Refinery == X[x,2]),2736-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = aaa[which(aaa$Refinery == X[x,2]),2787-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = aaa[which(aaa$Refinery == X[x,2]),2838-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = aaa[which(aaa$Refinery == X[x,2]),2889-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = aaa[which(aaa$Refinery == X[x,2]),2940-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = aaa[which(aaa$Refinery == X[x,2]),2991-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        }else{
          mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = aaa[which(aaa$Refinery == X[x,2]),2124-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = aaa[which(aaa$Refinery == X[x,2]),2175-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]*
            (aaa[which(aaa$Refinery == X[x,2]),2073+k]-aaa[which(aaa$Refinery == X[x,2]),3042+k])/(aaa[which(aaa$Refinery == X[x,2]),2072+k]-aaa[which(aaa$Refinery == X[x,2]),3041+k])
          mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = aaa[which(aaa$Refinery == X[x,2]),2226-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = aaa[which(aaa$Refinery == X[x,2]),2277-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = aaa[which(aaa$Refinery == X[x,2]),2328-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = aaa[which(aaa$Refinery == X[x,2]),2379-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = aaa[which(aaa$Refinery == X[x,2]),2430-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = aaa[which(aaa$Refinery == X[x,2]),2481-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = aaa[which(aaa$Refinery == X[x,2]),2532-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          #减排量
          mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = aaa[which(aaa$Refinery == X[x,2]),2583-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = aaa[which(aaa$Refinery == X[x,2]),2634-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = aaa[which(aaa$Refinery == X[x,2]),2685-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = aaa[which(aaa$Refinery == X[x,2]),2736-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = aaa[which(aaa$Refinery == X[x,2]),2787-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = aaa[which(aaa$Refinery == X[x,2]),2838-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = aaa[which(aaa$Refinery == X[x,2]),2889-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = aaa[which(aaa$Refinery == X[x,2]),2940-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = aaa[which(aaa$Refinery == X[x,2]),2991-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        }
        #计算总减排量
        mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
      }
    }
  }
  kkkk = sample(1:10000000000,1)
  write.csv(mydata, paste("D:/refinery cost/Sensitivity of ealy biorefinery scenario for retrofitting period/","AnnouncedPledgesScenario",kkkk,".csv",sep=""))
}
# Set folder path
folder_path <- "D:/refinery cost/Sensitivity of ealy biorefinery scenario for retrofitting period"

# Loop until the number of files reaches 10000.
while (TRUE) {
  # Get the number of files in the folder
  file_list <- list.files(folder_path)
  file_count <- length(file_list)
  
  if (file_count < 10000) {
    result <- tryCatch({
      # Code that may cause errors
      parLapply(cl,1:XX,func)#######You can set it based on the number of cores on your computer.
    }, error = function(e) {
      # Actions to perform when an error occurs
      cat("An error occurred: ", conditionMessage(e), "\n")
      # Here you can add your desired error handling logic, or choose to skip it.
      z <- NA  # Assign an appropriate value to skip the error
    })
    cat("File count is less than 10000. Continuing with code execution...\n")
    # Continue running other operations
  } else {
    # Exit the loop when the number of files reaches 10,000.
    cat("File count is now 10000. Exiting the loop...\n")
    break
  }
}

#For emissions reduction
library(parallel)
library(triangle)
detectCores(logical=F)
cl<-makeCluster( )#######You can set it based on the number of cores on your computer.
func<-function(x){
  library(triangle)
  mydata = read.csv('D:/refinery cost/Announced Pledges Scenario.csv', sep=",", header=TRUE, na.strings = "")
  mydata1 = read.csv('D:/refinery cost/Uncertainty of emissions.csv', sep=",", header=TRUE, na.strings = "")
  mydata2 = read.csv('D:/refinery cost/Uncertainty of economic cost.csv', sep=",", header=TRUE, na.strings = "")
  
  options(warn = -1)
  mydata[is.na(mydata)] <- 0
  for (k in 1:50) {
    #k=21
    aa = mydata[which(mydata$Start.Year <= 2020+k),]
    thresholds <- aa[, 1866]  # 保存第 1866 列的值
    #确保最后一个改造周期无改造技术
    a <- suppressWarnings(aa[mapply(function(row, threshold) sum(row != 0) > threshold, 
                                    split(aa[, (125+k):175], row(aa)), thresholds), ])
    bb = a[which((k+2020-a$Start.Year-a$Low.carbon.window)>=0),]
    which(bb$Refinery=="Mumbai II")
    #bb1 = bb
    #bb1 <- bb[apply(bb[, 390:(390+k)], 1, function(row) {
    # 过滤掉 'none' 的值
    #  non_none_values <- row[row != 'none']
    
    # 获取不重复的非 'none' 值，并检查是否不超过 5 个
    #  length(unique(non_none_values)) < 5
    #}), ]
    # Define the column range
    cols_to_check <- 390:(390 + k)
    # Apply the function to each column
    #清除掉bb中非none值中重复的最前面的值
    if(length(bb$X)==0){bb = bb}else{
      bb[, cols_to_check] <- t(apply(bb[, cols_to_check], 1, function(row) {
        # Identify non-'none' values and their last occurrences
        non_none_values <- row[row != 'none']
        last_occurrences <- rev(duplicated(rev(non_none_values)))
        
        # Set earlier duplicates to 'none'
        row[row != 'none'][last_occurrences] <- 'none'
        return(row)
      }))
    }
    #选取bb中生命周期结束的设备，并进行改造
    filter_rows <- function(row) {
      for (col_index in 390:(390 + k)) {
        if (row[col_index] %in% c('biomassgasification')) {
          if ((k - (col_index - 390)) >= 40) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('PV')) {
          if ((k - (col_index - 390)) >= 40) {
            return(TRUE)
          }
        } else if (row[col_index] == 'eSMRpostcombustionatSMR') {
          if ((k - (col_index - 390)) >= 25) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('postcombustionatutilities')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('oxycombustionatutilities')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('postcombustionatFCC')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('oxycombustionatFCC')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('energyefficiency')) {
          if ((k - (col_index - 390)) > 50) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('biocrude')) {
          if ((k - (col_index - 390)) > 50) {
            return(TRUE)
          }
        }
      }
      return(FALSE)
    }
    bb2 <- bb[apply(bb, 1, filter_rows), ]
    cols <- 390:(390 + k)
    
    bb2 <- bb2[!apply(bb2[, cols], 1, function(row) {
      any(row == "PV") && any(row == "eSMRpostcombustionatSMR")
    }), ]
    #bb3 <- bb1[apply(bb1, 1, filter_rows), ]
    #bb2[,390:(390+k)] = bb3[,390:(390+k)]
    #选取按照周期本应进行改造的设备
    # Define the range of columns (390 to 390 + k)
    col_range <- 390:(390 + k)
    # Find the last non-"none" column position for each row within the specified column range
    last_non_none_positions <- apply(bb[, col_range], 1, function(row) {
      # Get positions of non-"none" values
      non_none_positions <- which(row != "none")
      
      # Return the maximum position if any non-"none" values exist; otherwise return NA
      if (length(non_none_positions) > 0) {
        return(max(non_none_positions))
      } else {
        return(-10000)
      }
    })
    # Calculate the condition (k - last_non_none_position > column 1866 value)
    condition <- (k - (last_non_none_positions-1)) > (bb[, 1866]-5)
    
    # Select the rows where the condition is TRUE and last_non_none_positions is not NAb[c,8]=="Hydroskimming"|b[c,8]=="Medium (GO-HC)"|b[c,8]=="Mediumn (FCC&GO-HC)"|b[c,8]=="Medium (FCC)"
    selected_rows <- bb[condition, ]
    head(mydata$退役次序)
    selected_rows11 <- selected_rows[which(selected_rows$退役次序==1|selected_rows$退役次序==2),]
    selected_rows22 <- selected_rows[which(selected_rows$退役次序==3),]
    selected_rows1 <- selected_rows11[which(selected_rows11$FCC..kg.bbl.==0),]
    selected_rows2 <- selected_rows11[which(selected_rows11$FCC..kg.bbl.!=0),]
    selected_rows3 <- selected_rows22[which(selected_rows22$FCC..kg.bbl.==0),]
    selected_rows4 <- selected_rows22[which(selected_rows22$FCC..kg.bbl.!=0),]
    which(selected_rows4$Refinery=="Mumbai II")
    # 过滤掉 'none' 的值
    # 获取不重复的非 'none' 值，并检查是否不超过 5 个
    selected_rows1 <- selected_rows1[apply(selected_rows1[, 390:(390+k)], 1, function(row) {
      non_none_values <- row[row != 'none' & row != 'energyefficiency']
      length(unique(non_none_values)) < 2
    }), ]
    selected_rows2 <- selected_rows2[apply(selected_rows2[, 390:(390+k)], 1, function(row) {
      non_none_values <- row[row != 'none' & row != 'energyefficiency']
      length(unique(non_none_values)) < 3
    }), ]
    if(k<=20){
      selected_rows3 <- selected_rows3[apply(selected_rows3[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 2
      }), ]
      selected_rows4 <- selected_rows4[apply(selected_rows4[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 3
      }), ]
    }else{
      selected_rows3 <- selected_rows3[apply(selected_rows3[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 3
      }), ]
      selected_rows4 <- selected_rows4[apply(selected_rows4[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 4
      }), ] 
    }
    selected_rows <- rbind(selected_rows1,selected_rows2,selected_rows3,selected_rows4)
    combined_rows <- rbind(bb2, selected_rows)
    combined_unique_rows <- unique(combined_rows)
    b = combined_unique_rows
    #b[which(b$Refinery=='Jurong Island I'),]
    if (length(b$X) == 0){aaa = mydata} else{
      for (c in 1:length(b$Refinery)){
        #b[c,]$Final.Type
        #c=7,k=5
        # Define the dataset f
        g <- as.vector(unlist(b[c,391:(390+k)]))
        f <- unique(g)
        f <- f[f != "none"]
        #uncertainty of mitigation potential
        if(b[c,]$退役次序==3|b[c,]$退役次序==2){
          UNpa1 = rtriangle(1, a = 0, b = 0.16+0.16*0.3, c = 0.16)
          UNpa2 = rtriangle(1, a = 0, b = 0.145849923+0.145849923*0.3, c = 0.145849923)
          UNpa3 = rtriangle(1, a = 0, b = 0.050329886+0.050329886*0.3, c = 0.050329886)
          UNpa4 = rtriangle(1, a = 0, b = 0.05692758+0.05692758*0.3, c = 0.05692758)
        }else{
          UNpa1 = rtriangle(1, a = 0.16-0.16*0.3*1.645, b = 0.16+0.16*0.3, c = 0.16)
          UNpa2 = rtriangle(1, a = 0.145849923-0.145849923*0.3, b = 0.145849923+0.145849923*0.3, c = 0.145849923)
          UNpa3 = rtriangle(1, a = 0.050329886-0.050329886*0.3, b = 0.050329886+0.050329886*0.3, c = 0.050329886)
          UNpa4 = rtriangle(1, a = 0.05692758-0.05692758*0.3, b = 0.05692758+0.05692758*0.3, c = 0.05692758) 
        }
        UNpa5 = rtriangle(1, a = 0.85-0.85*0.3, b = 1, c = 0.85)
        UNpa6 = rtriangle(1, a = 0.87-0.87*0.3, b = 1, c = 0.87)
        UNpa7 = rtriangle(1, a = 0.90-0.90*0.3, b = 1, c = 0.90)
        UNpa8 = rtriangle(1, a = 0.99-0.99*0.3, b = 1, c = 0.99)
        UNpa9 = rtriangle(1, a = 0.95-0.95*0.3, b = 1, c = 0.95)
        UNpa10 = rtriangle(1, a = 1-1*0.3, b = 1, c = 1)
        UNpa1X = rtriangle(1, a = 0.486-0.486*0.3, b = 0.486+0.486*0.3, c = 0.486)
        UNpa11 = 30.8
        UNpa12 = 3.95
        UNpa13 = 15.6
        UNpa14 = 15.45
        UNpaFuel1 = rtriangle(1, a = 0.0673-0.0673*0.3, b = 0.0673+0.0673*0.3, c = 0.0673)
        UNpaFuel2 = rtriangle(1, a = 0.05631-0.05631*0.3, b = 0.0673+0.05631*0.3, c = 0.05631)
        EFC = (b[c,230]-b[c,2020])*UNpa1+b[c,2020]*UNpa2+(UNpa3+UNpa4)*(b[c,231]+b[c,232])
        #生物原油的减排量
        BC = rtriangle(1, a = b[c,3042]-b[c,3042]*0.3*1.645, b = b[c,3042]+b[c,3042]*0.3*1.645, c = b[c,3042])
        
        if (any(grepl("energyefficiency", g))) {
          #熔炉和锅炉的减排量
          PCFB = (b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa5-(b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa5*(3.85*UNpaFuel1+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
          OCFB = (b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa6-(b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa6*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
          #FCC的减排量
          PCF = b[c,232]*(1-UNpa3-UNpa4)*UNpa7-b[c,232]*(1-UNpa3-UNpa4)*UNpa7*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
          OCF = b[c,232]*(1-UNpa3-UNpa4)*UNpa8-b[c,232]*(1-UNpa3-UNpa4)*UNpa8*(0.01*UNpaFuel1+0.37*3.6*0.3283*b[c,288+k]/b[c,288])-b[c,234]*3*(0.07*UNpaFuel1+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
          #SMR的减排量
          ESMRCCS = b[c,231]*(1-UNpa3-UNpa4)*UNpa1X+b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
          BG = b[c,231]*(1-UNpa3-UNpa4)-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*UNpaFuel2*b[c,233]
          SPV = b[c,231]*(1-UNpa3-UNpa4)*UNpa10
          SMRCCS = b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        } else {
          #熔炉和锅炉的减排量
          PCFB = b[c,230]*UNpa5-b[c,230]*UNpa5*(3.85*UNpaFuel1+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
          OCFB = b[c,230]*UNpa6-b[c,230]*UNpa6*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
          #FCC的减排量
          PCF = b[c,232]*UNpa7-b[c,232]*UNpa7*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
          OCF = b[c,232]*UNpa8-b[c,232]*UNpa8*(0.01*UNpaFuel1+0.37*3.6*0.3283*b[c,288+k]/b[c,288])+b[c,234]*3*(0.07*UNpaFuel1+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
          #SMR的减排量
          ESMRCCS = b[c,231]*UNpa1X+b[c,231]*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
          BG = b[c,231]-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*UNpaFuel2*b[c,233]
          SPV = b[c,231]*UNpa10
          SMRCCS = b[c,231]*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        }
        #PCS = b[c,231]*0.05+b[c,231]*0.95*(5.97*(1.07564*0.05631+0.00536*0.3283*b[c,288+k]/b[c,288])+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        #uncertainty of economic costs
        CEFC = ((b[c,230]-b[c,2020])*UNpa1*UNpa11+b[c,2020]*UNpa2*UNpa12+(UNpa3*UNpa13+UNpa4*UNpa14)*(b[c,231]+b[c,232]))/1000/1.03^k#后续更改
        
        Ee = mydata2[k,4]
        Ii = mydata2[50+k,4]
        Jj = mydata2[100+k,4]
        Hh = mydata2[150+k,4]
        Gg = mydata2[200+k,4]
        Jjj = mydata2[250+k,4]
        Kk = mydata2[300+k,4]
        Ll = mydata2[350+k,4]
        Mm = mydata2[400+k,4]
        Nn = mydata2[450+k,4]
        
        #生物原油的减排成本
        CBC = Ee-b[c,3042+k]#后续更改
        #熔炉和锅炉的减排成本
        CPCFB = Ii*PCFB
        COCFB = Jj*OCFB
        #熔炉和锅炉的减排成本
        CPCF = Hh*PCF
        COCF = Gg*OCF
        #CPCS = b[c,640+k]
        CESMRCCS = (Nn-Mm)*b[c,233]+Jjj*SMRCCS
        CBG = (Kk-Mm)*b[c,233]
        CSPV = (Ll-Mm)*b[c,233]
        #能源效率提升技术的每kgCO2减排成本
        ACEFC = CEFC/EFC
        #生物原油的每kgCO2减排成本
        ACBC = CBC/BC
        #熔炉和锅炉的每kgCO2减排成本
        ACPCFB = Ii
        ACOCFB = Jj
        #FCC的每kgCO2减排成本
        ACPCF = Hh
        ACOCF = Gg
        #CPCS = b[c,640+k]
        #加氢装置的每kgCO2减排成本
        ACESMRCCS = ((Nn-Mm)*b[c,233]+Jjj*SMRCCS)/ESMRCCS
        ACBG = CBG/BG
        ACSPV = CSPV/SPV
        #CBG = b[c,690+k]*b[c,233]/(b[c,231]-g)+100000000
        #CSPV = b[c,740+k]*b[c,233]/(b[c,231]-jj)+100000000
        
        # Define the datasets
        energyefficiency = c('energyefficiency',CEFC,EFC,0,ACEFC,50)
        biocrude = c('biocrude',CBC,BC,51,ACBC,50)
        postcombustionatutilities = c('postcombustionatutilities',CPCFB,PCFB,102,ACPCFB,30)
        oxycombustionatutilities = c('oxycombustionatutilities',COCFB,OCFB,153,ACOCFB,30)
        postcombustionatFCC = c('postcombustionatFCC',CPCF,PCF,204,ACPCF,30)
        oxycombustionatFCC = c('oxycombustionatFCC',COCF,OCF,255,ACOCF,30)
        eSMRpostcombustionatSMR = c('eSMRpostcombustionatSMR',CESMRCCS,ESMRCCS,306,ACESMRCCS,25)
        biomassgasification = c('biomassgasification',CBG,BG,357,ACBG,40)
        PV = c('PV',CSPV,SPV,408,ACSPV,40)
        dataseta <- data.frame(energyefficiency)
        datasetb <- data.frame(biocrude)
        if(k<=10){datasetc <- data.frame(oxycombustionatutilities)}else{datasetc <- data.frame(postcombustionatutilities, oxycombustionatutilities)}
        datasetd <- data.frame(postcombustionatFCC, oxycombustionatFCC)
        if(k<=10){datasete <- data.frame(eSMRpostcombustionatSMR, biomassgasification)}else{datasete <- data.frame(eSMRpostcombustionatSMR, biomassgasification, PV)}
        datasetc1 <- data.frame(postcombustionatutilities, oxycombustionatutilities)
        datasete1 <- data.frame(eSMRpostcombustionatSMR,biomassgasification,PV)
        # List of datasetsunique(mydata[,8])
        if(b[c,8]=="Hydroskimming"|b[c,8]=="Medium (GO-HC)"|b[c,8]=="Mediumn (FCC&GO-HC)"|b[c,8]=="Medium (FCC)"){
          if(b[c,232]!=0&b[c,226]<=2050&k<=5){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          }else if(b[c,232]!=0&b[c,226]>2050&k<=10){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]<=2050&k<=5){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]>2050&k<=10){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]<=2050&k>5){
            datasets <- list(datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]>2050&k>10){
            datasets <- list(datasetc = datasetc, datasete = datasete)
          }else{
            datasets <- list(datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          }
        }else{
          if(k<=20){
            if(b[c,232]!=0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]!=0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k>5){
              datasets <- list(datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k>10){
              datasets <- list(datasetc = datasetc, datasete = datasete)
            }else{
              datasets <- list(datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            } 
          }else{
            if(b[c,232]!=0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]!=0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k>5){
              datasets <- list(datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k>10){
              datasets <- list(datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else{
              datasets <- list(datasetb = datasetb, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            } 
          } 
        }
        datasets1 <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc1, datasetd = datasetd, datasete = datasete1)
        non_none_elements <- g[g != "none"]
        positions <- which(g != "none")
        收集 = data.frame(Element = non_none_elements, Position = positions)
        library(dplyr)
        extracted_list <- lapply(datasets1, function(df) df[, names(df) %in% 收集$Element, drop = FALSE])
        年份 <- data.frame(
          Element = unlist(bind_cols(extracted_list)[1,]),
          Year = unlist(bind_cols(extracted_list)[6,])
        )
        if(length(年份)==0){result=c()}else{
          colnames(年份) = c("Element","Year")
          merged_data <- merge(收集, 年份, by = "Element")
          result <- merged_data[(k-merged_data$Position+1) > as.numeric(merged_data$Year), ]}
        # Remove datasets that contain any elements from f
        filtered_datasets <- Filter(function(df) {!any(colnames(df) %in% f)}, datasets)
        if(length(f)==0){
          if(b[c,226]<=2050&k<=5){
            #统计技术
            mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }else if(b[c,226]>2050&k<=10){
            #统计技术
            mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k] 
          }else{
            # 找到每个dataset的第三行值
            third_row_values <- sapply(filtered_datasets, function(x) {
              if (is.data.frame(x)) {
                return(max(as.numeric(x[3,]), na.rm = TRUE))
              } else {
                return(as.numeric(x[3]))
              }
            })
            # 找到第三行中最大值对应的dataset
            max_third_row_dataset <- names(which.max(third_row_values))
            # 提取该dataset
            selected_dataset <- filtered_datasets[[max_third_row_dataset]]
            # 找到第五行值最小的列
            min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
            min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
            #统计技术
            mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }
          #计算总减排量
          mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                          mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                          +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
          #计算总成本
          mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
            mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
            +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
        }else if(
          length(unlist(result[1]))!=0
        ){
          g[unlist(result[2])]="none"
          f <- unique(g)
          f <- f[f != "none"]
          technology = c()
          for (i in 1:length(f)) {
            #i=1
            # Find datasets containing 'biocrude'
            biocrude_columns <- lapply(datasets1, function(df) {
              if (any(grepl(f[i], df))) {
                return(df[, grepl(f[i], df)])
              }
              return(NULL)
            })
            
            # Filter out NULL elements
            columns <- Filter(Negate(is.null), biocrude_columns)
            
            # Display the datasets containing 'biocrude'
            second_elements <- lapply(columns, function(df) df[2])
            columns = c(unlist(columns),which(g==lapply(columns, function(df) df[1])))
            columns[2:7] <- lapply(columns[2:7], as.numeric)
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            if(columns[1]=='biocrude'){
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }else{
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }
            technology = rbind(technology, columns)
          }
          colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
          target_dataset <- datasets1[[which(sapply(datasets1, function(df) result[1,1] %in% colnames(df)))]]
          # 提取第五行，并将其转换为数值类型，排除列名行
          fifth_row <- as.numeric(target_dataset[5, ])
          # 找到第五行中数值最小的那列的索引
          min_column_index <- which.min(fifth_row)
          # 提取该列
          min_column_extracted <- target_dataset[, min_column_index, drop=FALSE]
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算总减排量
          mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                          mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                          +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
          #计算总成本
          mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
            mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
            +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
        }else{
          #找到已经使用的技术
          technology = c()
          for (i in 1:length(f)) {
            #i=1
            # Find datasets containing 'biocrude'
            biocrude_columns <- lapply(datasets1, function(df) {
              if (any(grepl(f[i], df))) {
                return(df[, grepl(f[i], df)])
              }
              return(NULL)
            })
            
            # Filter out NULL elements
            columns <- Filter(Negate(is.null), biocrude_columns)
            
            # Display the datasets containing 'biocrude'
            second_elements <- lapply(columns, function(df) df[2])
            columns = c(unlist(columns),which(g==lapply(columns, function(df) df[1])))
            columns[2:7] <- lapply(columns[2:7], as.numeric)
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            head(mydata[which(mydata$Refinery == b[c,2]),176:180])
            #计算成本
            if(columns[1]=='biocrude'){
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }else{
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }
            technology = rbind(technology, columns)
          }
          colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
          #,"所在技术部署位置"
          # 找到每个dataset的第三行值
          third_row_values <- sapply(filtered_datasets, function(x) {
            if (is.data.frame(x)) {
              return(max(as.numeric(x[3,]), na.rm = TRUE))
            } else {
              return(as.numeric(x[3]))
            }
          })
          # 找到第三行中最大值对应的dataset
          max_third_row_dataset <- names(which.max(third_row_values))
          # 提取该dataset
          selected_dataset <- filtered_datasets[[max_third_row_dataset]]
          # 找到第五行值最小的列
          min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
          min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算总减排量
          mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                          mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                          +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
          #计算总成本
          mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
            mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
            +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
        }
      }
    }
    if(length(b$X)==0){aaa=mydata}else{aaa = mydata[-b$X,]}
    X = aaa[which(aaa[,125+k] > 0),]
    for (x in 1:length(X$Refinery)) {
      #x=1
      if (mydata[which(mydata$Refinery == X[x,2]),12] == 2020+k){
        #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
        #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
        #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
        #总减排成本
        mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = 0
        #减排量
        mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = 0
        #计算总减排量
        mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
      }else{
        #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
        #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
        #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
        #总减排成本(aaa[which(aaa$Refinery == X[x,2]),2073+k]-aaa[which(aaa$Refinery == X[x,2]),3042+k])
        if(k==1){
          mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = aaa[which(aaa$Refinery == X[x,2]),2124-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = aaa[which(aaa$Refinery == X[x,2]),2175-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = aaa[which(aaa$Refinery == X[x,2]),2226-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = aaa[which(aaa$Refinery == X[x,2]),2277-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = aaa[which(aaa$Refinery == X[x,2]),2328-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = aaa[which(aaa$Refinery == X[x,2]),2379-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = aaa[which(aaa$Refinery == X[x,2]),2430-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = aaa[which(aaa$Refinery == X[x,2]),2481-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = aaa[which(aaa$Refinery == X[x,2]),2532-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          #减排量
          mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = aaa[which(aaa$Refinery == X[x,2]),2583-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = aaa[which(aaa$Refinery == X[x,2]),2634-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = aaa[which(aaa$Refinery == X[x,2]),2685-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = aaa[which(aaa$Refinery == X[x,2]),2736-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = aaa[which(aaa$Refinery == X[x,2]),2787-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = aaa[which(aaa$Refinery == X[x,2]),2838-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = aaa[which(aaa$Refinery == X[x,2]),2889-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = aaa[which(aaa$Refinery == X[x,2]),2940-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = aaa[which(aaa$Refinery == X[x,2]),2991-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        }else{
          mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = aaa[which(aaa$Refinery == X[x,2]),2124-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = aaa[which(aaa$Refinery == X[x,2]),2175-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]*
            (aaa[which(aaa$Refinery == X[x,2]),2073+k]-aaa[which(aaa$Refinery == X[x,2]),3042+k])/(aaa[which(aaa$Refinery == X[x,2]),2072+k]-aaa[which(aaa$Refinery == X[x,2]),3041+k])
          mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = aaa[which(aaa$Refinery == X[x,2]),2226-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = aaa[which(aaa$Refinery == X[x,2]),2277-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = aaa[which(aaa$Refinery == X[x,2]),2328-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = aaa[which(aaa$Refinery == X[x,2]),2379-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = aaa[which(aaa$Refinery == X[x,2]),2430-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = aaa[which(aaa$Refinery == X[x,2]),2481-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = aaa[which(aaa$Refinery == X[x,2]),2532-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          #减排量
          mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = aaa[which(aaa$Refinery == X[x,2]),2583-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = aaa[which(aaa$Refinery == X[x,2]),2634-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = aaa[which(aaa$Refinery == X[x,2]),2685-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = aaa[which(aaa$Refinery == X[x,2]),2736-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = aaa[which(aaa$Refinery == X[x,2]),2787-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = aaa[which(aaa$Refinery == X[x,2]),2838-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = aaa[which(aaa$Refinery == X[x,2]),2889-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = aaa[which(aaa$Refinery == X[x,2]),2940-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = aaa[which(aaa$Refinery == X[x,2]),2991-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        }
        #计算总减排量
        mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
      }
    }
  }
  kkkk = sample(1:10000000000,1)
  write.csv(mydata, paste("D:/refinery cost/Sensitivity of ealy biorefinery scenario for emissions reduction/","AnnouncedPledgesScenario",kkkk,".csv",sep=""))
}
# Set folder path
folder_path <- "D:/refinery cost/Sensitivity of ealy biorefinery scenario for emissions reduction"

# Loop until the number of files reaches 10000.
while (TRUE) {
  # Get the number of files in the folder
  file_list <- list.files(folder_path)
  file_count <- length(file_list)
  
  if (file_count < 10000) {
    result <- tryCatch({
      # Code that may cause errors
      parLapply(cl,1:XX,func)#######You can set it based on the number of cores on your computer.
    }, error = function(e) {
      # Actions to perform when an error occurs
      cat("An error occurred: ", conditionMessage(e), "\n")
      # Here you can add your desired error handling logic, or choose to skip it.
      z <- NA  # Assign an appropriate value to skip the error
    })
    cat("File count is less than 10000. Continuing with code execution...\n")
    # Continue running other operations
  } else {
    # Exit the loop when the number of files reaches 10,000.
    cat("File count is now 10000. Exiting the loop...\n")
    break
  }
}

#For economic cost
library(parallel)
library(triangle)
detectCores(logical=F)
cl<-makeCluster( )#######You can set it based on the number of cores on your computer.
func<-function(x){
  library(triangle)
  mydata = read.csv('D:/refinery cost/Announced Pledges Scenario.csv', sep=",", header=TRUE, na.strings = "")
  mydata1 = read.csv('D:/refinery cost/Uncertainty of emissions.csv', sep=",", header=TRUE, na.strings = "")
  mydata2 = read.csv('D:/refinery cost/Uncertainty of economic cost.csv', sep=",", header=TRUE, na.strings = "")
  
  options(warn = -1)
  mydata[is.na(mydata)] <- 0
  for (k in 1:50) {
    #k=21
    aa = mydata[which(mydata$Start.Year <= 2020+k),]
    thresholds <- aa[, 1866]  # 保存第 1866 列的值
    #确保最后一个改造周期无改造技术
    a <- suppressWarnings(aa[mapply(function(row, threshold) sum(row != 0) > threshold, 
                                    split(aa[, (125+k):175], row(aa)), thresholds), ])
    bb = a[which((k+2020-a$Start.Year-a$Low.carbon.window)>=0),]
    which(bb$Refinery=="Mumbai II")
    #bb1 = bb
    #bb1 <- bb[apply(bb[, 390:(390+k)], 1, function(row) {
    # 过滤掉 'none' 的值
    #  non_none_values <- row[row != 'none']
    
    # 获取不重复的非 'none' 值，并检查是否不超过 5 个
    #  length(unique(non_none_values)) < 5
    #}), ]
    # Define the column range
    cols_to_check <- 390:(390 + k)
    # Apply the function to each column
    #清除掉bb中非none值中重复的最前面的值
    if(length(bb$X)==0){bb = bb}else{
      bb[, cols_to_check] <- t(apply(bb[, cols_to_check], 1, function(row) {
        # Identify non-'none' values and their last occurrences
        non_none_values <- row[row != 'none']
        last_occurrences <- rev(duplicated(rev(non_none_values)))
        
        # Set earlier duplicates to 'none'
        row[row != 'none'][last_occurrences] <- 'none'
        return(row)
      }))
    }
    #选取bb中生命周期结束的设备，并进行改造
    filter_rows <- function(row) {
      for (col_index in 390:(390 + k)) {
        if (row[col_index] %in% c('biomassgasification')) {
          if ((k - (col_index - 390)) >= 40) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('PV')) {
          if ((k - (col_index - 390)) >= 40) {
            return(TRUE)
          }
        } else if (row[col_index] == 'eSMRpostcombustionatSMR') {
          if ((k - (col_index - 390)) >= 25) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('postcombustionatutilities')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('oxycombustionatutilities')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('postcombustionatFCC')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('oxycombustionatFCC')) {
          if ((k - (col_index - 390)) >= 30) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('energyefficiency')) {
          if ((k - (col_index - 390)) > 50) {
            return(TRUE)
          }
        } else if (row[col_index] %in% c('biocrude')) {
          if ((k - (col_index - 390)) > 50) {
            return(TRUE)
          }
        }
      }
      return(FALSE)
    }
    bb2 <- bb[apply(bb, 1, filter_rows), ]
    cols <- 390:(390 + k)
    
    bb2 <- bb2[!apply(bb2[, cols], 1, function(row) {
      any(row == "PV") && any(row == "eSMRpostcombustionatSMR")
    }), ]
    #bb3 <- bb1[apply(bb1, 1, filter_rows), ]
    #bb2[,390:(390+k)] = bb3[,390:(390+k)]
    #选取按照周期本应进行改造的设备
    # Define the range of columns (390 to 390 + k)
    col_range <- 390:(390 + k)
    # Find the last non-"none" column position for each row within the specified column range
    last_non_none_positions <- apply(bb[, col_range], 1, function(row) {
      # Get positions of non-"none" values
      non_none_positions <- which(row != "none")
      
      # Return the maximum position if any non-"none" values exist; otherwise return NA
      if (length(non_none_positions) > 0) {
        return(max(non_none_positions))
      } else {
        return(-10000)
      }
    })
    # Calculate the condition (k - last_non_none_position > column 1866 value)
    condition <- (k - (last_non_none_positions-1)) > (bb[, 1866]-5)
    
    # Select the rows where the condition is TRUE and last_non_none_positions is not NAb[c,8]=="Hydroskimming"|b[c,8]=="Medium (GO-HC)"|b[c,8]=="Mediumn (FCC&GO-HC)"|b[c,8]=="Medium (FCC)"
    selected_rows <- bb[condition, ]
    head(mydata$退役次序)
    selected_rows11 <- selected_rows[which(selected_rows$退役次序==1|selected_rows$退役次序==2),]
    selected_rows22 <- selected_rows[which(selected_rows$退役次序==3),]
    selected_rows1 <- selected_rows11[which(selected_rows11$FCC..kg.bbl.==0),]
    selected_rows2 <- selected_rows11[which(selected_rows11$FCC..kg.bbl.!=0),]
    selected_rows3 <- selected_rows22[which(selected_rows22$FCC..kg.bbl.==0),]
    selected_rows4 <- selected_rows22[which(selected_rows22$FCC..kg.bbl.!=0),]
    which(selected_rows4$Refinery=="Mumbai II")
    # 过滤掉 'none' 的值
    # 获取不重复的非 'none' 值，并检查是否不超过 5 个
    selected_rows1 <- selected_rows1[apply(selected_rows1[, 390:(390+k)], 1, function(row) {
      non_none_values <- row[row != 'none' & row != 'energyefficiency']
      length(unique(non_none_values)) < 2
    }), ]
    selected_rows2 <- selected_rows2[apply(selected_rows2[, 390:(390+k)], 1, function(row) {
      non_none_values <- row[row != 'none' & row != 'energyefficiency']
      length(unique(non_none_values)) < 3
    }), ]
    if(k<=20){
      selected_rows3 <- selected_rows3[apply(selected_rows3[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 2
      }), ]
      selected_rows4 <- selected_rows4[apply(selected_rows4[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 3
      }), ]
    }else{
      selected_rows3 <- selected_rows3[apply(selected_rows3[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 3
      }), ]
      selected_rows4 <- selected_rows4[apply(selected_rows4[, 390:(390+k)], 1, function(row) {
        non_none_values <- row[row != 'none' & row != 'energyefficiency']
        length(unique(non_none_values)) < 4
      }), ] 
    }
    selected_rows <- rbind(selected_rows1,selected_rows2,selected_rows3,selected_rows4)
    combined_rows <- rbind(bb2, selected_rows)
    combined_unique_rows <- unique(combined_rows)
    b = combined_unique_rows
    #b[which(b$Refinery=='Jurong Island I'),]
    if (length(b$X) == 0){aaa = mydata} else{
      for (c in 1:length(b$Refinery)){
        #b[c,]$Final.Type
        #c=7,k=5
        # Define the dataset f
        g <- as.vector(unlist(b[c,391:(390+k)]))
        f <- unique(g)
        f <- f[f != "none"]
        #uncertainty of mitigation potential
        
        UNpa1 = 0.16
        UNpa2 = 0.145849923
        UNpa3 = 0.050329886
        UNpa4 = 0.05692758 
        UNpa5 = 0.85
        UNpa6 = 0.87
        UNpa7 = 0.90
        UNpa8 = 0.99
        UNpa9 = 0.95
        UNpa10 = 1
        UNpa1X = 0.486
        UNpa11 = rtriangle(1, a = 30.8-30.8*0.3, b = 30.8+30.8*0.3, c = 30.8)
        UNpa12 = rtriangle(1, a = 3.95-3.95*0.3, b = 3.95+3.95*0.3, c = 3.95)
        UNpa13 = rtriangle(1, a = 15.6-15.6*0.3, b = 15.6+15.6*0.3, c = 15.6)
        UNpa14 = rtriangle(1, a = 15.45-15.45*0.3, b = 15.45+15.45*0.3, c = 15.45)
        UNpaFuel1 = 0.0673
        UNpaFuel2 = 0.05631
        EFC = (b[c,230]-b[c,2020])*UNpa1+b[c,2020]*UNpa2+(UNpa3+UNpa4)*(b[c,231]+b[c,232])
        #生物原油的减排量
        BC = b[c,3042]
        
        if (any(grepl("energyefficiency", g))) {
          #熔炉和锅炉的减排量
          PCFB = (b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa5-(b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa5*(3.85*UNpaFuel1+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
          OCFB = (b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa6-(b[c,230]*(1-UNpa1)+b[c,2020]*UNpa1-b[c,2020]*UNpa2)*UNpa6*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
          #FCC的减排量
          PCF = b[c,232]*(1-UNpa3-UNpa4)*UNpa7-b[c,232]*(1-UNpa3-UNpa4)*UNpa7*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
          OCF = b[c,232]*(1-UNpa3-UNpa4)*UNpa8-b[c,232]*(1-UNpa3-UNpa4)*UNpa8*(0.01*UNpaFuel1+0.37*3.6*0.3283*b[c,288+k]/b[c,288])-b[c,234]*3*(0.07*UNpaFuel1+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
          #SMR的减排量
          ESMRCCS = b[c,231]*(1-UNpa3-UNpa4)*UNpa1X+b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
          BG = b[c,231]*(1-UNpa3-UNpa4)-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*UNpaFuel2*b[c,233]
          SPV = b[c,231]*(1-UNpa3-UNpa4)*UNpa10
          SMRCCS = b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa3-UNpa4)*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        } else {
          #熔炉和锅炉的减排量
          PCFB = b[c,230]*UNpa5-b[c,230]*UNpa5*(3.85*UNpaFuel1+0.55*3.6*0.3283*b[c,288+k]/b[c,288])
          OCFB = b[c,230]*UNpa6-b[c,230]*UNpa6*2*3.6*0.3283*b[c,288+k]/b[c,288]/10
          #FCC的减排量
          PCF = b[c,232]*UNpa7-b[c,232]*UNpa7*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
          OCF = b[c,232]*UNpa8-b[c,232]*UNpa8*(0.01*UNpaFuel1+0.37*3.6*0.3283*b[c,288+k]/b[c,288])+b[c,234]*3*(0.07*UNpaFuel1+0.30*3.6*0.3283*b[c,288+k]/b[c,288])
          #SMR的减排量
          ESMRCCS = b[c,231]*UNpa1X+b[c,231]*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])#后续更改
          BG = b[c,231]-0.98*3.6*b[c,233]*0.3283*b[c,288+k]/b[c,288]-6.22*UNpaFuel2*b[c,233]
          SPV = b[c,231]*UNpa10
          SMRCCS = b[c,231]*(1-UNpa1X)*UNpa9-b[c,231]*(1-UNpa1X)*UNpa9*(5.97*UNpaFuel1+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        }
        #PCS = b[c,231]*0.05+b[c,231]*0.95*(5.97*(1.07564*0.05631+0.00536*0.3283*b[c,288+k]/b[c,288])+0.20*3.6*0.3283*b[c,288+k]/b[c,288])
        #uncertainty of economic costs
        CEFC = ((b[c,230]-b[c,2020])*UNpa1*UNpa11+b[c,2020]*UNpa2*UNpa12+(UNpa3*UNpa13+UNpa4*UNpa14)*(b[c,231]+b[c,232]))/1000/1.03^k#后续更改
        
        Ee = rtriangle(1, a = mydata2[k,2], b = mydata2[k,3], c = mydata2[k,4])
        Ii = rtriangle(1, a = mydata2[50+k,2], b = mydata2[50+k,3], c = mydata2[50+k,4])
        Jj = rtriangle(1, a = mydata2[100+k,2], b = mydata2[100+k,3], c = mydata2[100+k,4])
        Hh = rtriangle(1, a = mydata2[150+k,2], b = mydata2[150+k,3], c = mydata2[150+k,4])
        Gg = rtriangle(1, a = mydata2[200+k,2], b = mydata2[200+k,3], c = mydata2[200+k,4])
        Jjj = rtriangle(1, a = mydata2[250+k,2], b = mydata2[250+k,3], c = mydata2[250+k,4])
        Kk = rtriangle(1, a = mydata2[300+k,2], b = mydata2[300+k,3], c = mydata2[300+k,4])
        Ll = rtriangle(1, a = mydata2[350+k,2], b = mydata2[350+k,3], c = mydata2[350+k,4])
        Mm = rtriangle(1, a = mydata2[400+k,2], b = mydata2[400+k,3], c = mydata2[400+k,4])
        Nn = rtriangle(1, a = mydata2[450+k,2], b = mydata2[450+k,3], c = mydata2[450+k,4])
        
        #生物原油的减排成本
        CBC = Ee-b[c,3042+k]#后续更改
        #熔炉和锅炉的减排成本
        CPCFB = Ii*PCFB
        COCFB = Jj*OCFB
        #熔炉和锅炉的减排成本
        CPCF = Hh*PCF
        COCF = Gg*OCF
        #CPCS = b[c,640+k]
        CESMRCCS = (Nn-Mm)*b[c,233]+Jjj*SMRCCS
        CBG = (Kk-Mm)*b[c,233]
        CSPV = (Ll-Mm)*b[c,233]
        #能源效率提升技术的每kgCO2减排成本
        ACEFC = CEFC/EFC
        #生物原油的每kgCO2减排成本
        ACBC = CBC/BC
        #熔炉和锅炉的每kgCO2减排成本
        ACPCFB = Ii
        ACOCFB = Jj
        #FCC的每kgCO2减排成本
        ACPCF = Hh
        ACOCF = Gg
        #CPCS = b[c,640+k]
        #加氢装置的每kgCO2减排成本
        ACESMRCCS = ((Nn-Mm)*b[c,233]+Jjj*SMRCCS)/ESMRCCS
        ACBG = CBG/BG
        ACSPV = CSPV/SPV
        #CBG = b[c,690+k]*b[c,233]/(b[c,231]-g)+100000000
        #CSPV = b[c,740+k]*b[c,233]/(b[c,231]-jj)+100000000
        
        # Define the datasets
        energyefficiency = c('energyefficiency',CEFC,EFC,0,ACEFC,50)
        biocrude = c('biocrude',CBC,BC,51,ACBC,50)
        postcombustionatutilities = c('postcombustionatutilities',CPCFB,PCFB,102,ACPCFB,30)
        oxycombustionatutilities = c('oxycombustionatutilities',COCFB,OCFB,153,ACOCFB,30)
        postcombustionatFCC = c('postcombustionatFCC',CPCF,PCF,204,ACPCF,30)
        oxycombustionatFCC = c('oxycombustionatFCC',COCF,OCF,255,ACOCF,30)
        eSMRpostcombustionatSMR = c('eSMRpostcombustionatSMR',CESMRCCS,ESMRCCS,306,ACESMRCCS,25)
        biomassgasification = c('biomassgasification',CBG,BG,357,ACBG,40)
        PV = c('PV',CSPV,SPV,408,ACSPV,40)
        dataseta <- data.frame(energyefficiency)
        datasetb <- data.frame(biocrude)
        if(k<=10){datasetc <- data.frame(oxycombustionatutilities)}else{datasetc <- data.frame(postcombustionatutilities, oxycombustionatutilities)}
        datasetd <- data.frame(postcombustionatFCC, oxycombustionatFCC)
        if(k<=10){datasete <- data.frame(eSMRpostcombustionatSMR, biomassgasification)}else{datasete <- data.frame(eSMRpostcombustionatSMR, biomassgasification, PV)}
        datasetc1 <- data.frame(postcombustionatutilities, oxycombustionatutilities)
        datasete1 <- data.frame(eSMRpostcombustionatSMR,biomassgasification,PV)
        # List of datasetsunique(mydata[,8])
        if(b[c,8]=="Hydroskimming"|b[c,8]=="Medium (GO-HC)"|b[c,8]=="Mediumn (FCC&GO-HC)"|b[c,8]=="Medium (FCC)"){
          if(b[c,232]!=0&b[c,226]<=2050&k<=5){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          }else if(b[c,232]!=0&b[c,226]>2050&k<=10){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]<=2050&k<=5){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]>2050&k<=10){
            datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]<=2050&k>5){
            datasets <- list(datasetc = datasetc, datasete = datasete)
          }else if(b[c,232]==0&b[c,226]>2050&k>10){
            datasets <- list(datasetc = datasetc, datasete = datasete)
          }else{
            datasets <- list(datasetc = datasetc, datasetd = datasetd, datasete = datasete)
          }
        }else{
          if(k<=20){
            if(b[c,232]!=0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]!=0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k>5){
              datasets <- list(datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k>10){
              datasets <- list(datasetc = datasetc, datasete = datasete)
            }else{
              datasets <- list(datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            } 
          }else{
            if(b[c,232]!=0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]!=0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k<=5){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k<=10){
              datasets <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]<=2050&k>5){
              datasets <- list(datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else if(b[c,232]==0&b[c,226]>2050&k>10){
              datasets <- list(datasetb = datasetb, datasetc = datasetc, datasete = datasete)
            }else{
              datasets <- list(datasetb = datasetb, datasetc = datasetc, datasetd = datasetd, datasete = datasete)
            } 
          } 
        }
        datasets1 <- list(dataseta = dataseta, datasetb = datasetb, datasetc = datasetc1, datasetd = datasetd, datasete = datasete1)
        non_none_elements <- g[g != "none"]
        positions <- which(g != "none")
        收集 = data.frame(Element = non_none_elements, Position = positions)
        library(dplyr)
        extracted_list <- lapply(datasets1, function(df) df[, names(df) %in% 收集$Element, drop = FALSE])
        年份 <- data.frame(
          Element = unlist(bind_cols(extracted_list)[1,]),
          Year = unlist(bind_cols(extracted_list)[6,])
        )
        if(length(年份)==0){result=c()}else{
          colnames(年份) = c("Element","Year")
          merged_data <- merge(收集, 年份, by = "Element")
          result <- merged_data[(k-merged_data$Position+1) > as.numeric(merged_data$Year), ]}
        # Remove datasets that contain any elements from f
        filtered_datasets <- Filter(function(df) {!any(colnames(df) %in% f)}, datasets)
        if(length(f)==0){
          if(b[c,226]<=2050&k<=5){
            #统计技术
            mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }else if(b[c,226]>2050&k<=10){
            #统计技术
            mydata[which(mydata$Refinery == b[c,2]),390+k] = datasets1$dataseta[1,]
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(datasets1$dataseta[4,])] = as.numeric(datasets1$dataseta[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k] 
          }else{
            # 找到每个dataset的第三行值
            third_row_values <- sapply(filtered_datasets, function(x) {
              if (is.data.frame(x)) {
                return(max(as.numeric(x[3,]), na.rm = TRUE))
              } else {
                return(as.numeric(x[3]))
              }
            })
            # 找到第三行中最大值对应的dataset
            max_third_row_dataset <- names(which.max(third_row_values))
            # 提取该dataset
            selected_dataset <- filtered_datasets[[max_third_row_dataset]]
            # 找到第五行值最小的列
            min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
            min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
            #统计技术
            mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          }
          #计算总减排量
          mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                          mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                          +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
          #计算总成本
          mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
            mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
            +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
        }else if(
          length(unlist(result[1]))!=0
        ){
          g[unlist(result[2])]="none"
          f <- unique(g)
          f <- f[f != "none"]
          technology = c()
          for (i in 1:length(f)) {
            #i=1
            # Find datasets containing 'biocrude'
            biocrude_columns <- lapply(datasets1, function(df) {
              if (any(grepl(f[i], df))) {
                return(df[, grepl(f[i], df)])
              }
              return(NULL)
            })
            
            # Filter out NULL elements
            columns <- Filter(Negate(is.null), biocrude_columns)
            
            # Display the datasets containing 'biocrude'
            second_elements <- lapply(columns, function(df) df[2])
            columns = c(unlist(columns),which(g==lapply(columns, function(df) df[1])))
            columns[2:7] <- lapply(columns[2:7], as.numeric)
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            #计算成本
            if(columns[1]=='biocrude'){
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }else{
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }
            technology = rbind(technology, columns)
          }
          colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
          target_dataset <- datasets1[[which(sapply(datasets1, function(df) result[1,1] %in% colnames(df)))]]
          # 提取第五行，并将其转换为数值类型，排除列名行
          fifth_row <- as.numeric(target_dataset[5, ])
          # 找到第五行中数值最小的那列的索引
          min_column_index <- which.min(fifth_row)
          # 提取该列
          min_column_extracted <- target_dataset[, min_column_index, drop=FALSE]
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算总减排量
          mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                          mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                          +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
          #计算总成本
          mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
            mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
            +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
        }else{
          #找到已经使用的技术
          technology = c()
          for (i in 1:length(f)) {
            #i=1
            # Find datasets containing 'biocrude'
            biocrude_columns <- lapply(datasets1, function(df) {
              if (any(grepl(f[i], df))) {
                return(df[, grepl(f[i], df)])
              }
              return(NULL)
            })
            
            # Filter out NULL elements
            columns <- Filter(Negate(is.null), biocrude_columns)
            
            # Display the datasets containing 'biocrude'
            second_elements <- lapply(columns, function(df) df[2])
            columns = c(unlist(columns),which(g==lapply(columns, function(df) df[1])))
            columns[2:7] <- lapply(columns[2:7], as.numeric)
            #计算减排量
            mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(columns[4])] = as.numeric(columns[3])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            head(mydata[which(mydata$Refinery == b[c,2]),176:180])
            #计算成本
            if(columns[1]=='biocrude'){
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = as.numeric(columns[2])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }else{
              mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(columns[4])] = mydata[which(mydata$Refinery == b[c,2]),2124-1+k+as.numeric(columns[4])]/mydata[which(mydata$Refinery == b[c,2]),175-1+k]*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
            }
            technology = rbind(technology, columns)
          }
          colnames(technology)<-c("减排技术类型","减排成本","减排潜力","所在表格位置","平均减排成本","生命周期","所在技术部署位置")
          #,"所在技术部署位置"
          # 找到每个dataset的第三行值
          third_row_values <- sapply(filtered_datasets, function(x) {
            if (is.data.frame(x)) {
              return(max(as.numeric(x[3,]), na.rm = TRUE))
            } else {
              return(as.numeric(x[3]))
            }
          })
          # 找到第三行中最大值对应的dataset
          max_third_row_dataset <- names(which.max(third_row_values))
          # 提取该dataset
          selected_dataset <- filtered_datasets[[max_third_row_dataset]]
          # 找到第五行值最小的列
          min_fifth_row_column <- colnames(selected_dataset)[which.min(as.numeric(selected_dataset[5,]))]
          min_column_extracted <- as.data.frame(selected_dataset[[min_fifth_row_column]])
          #统计技术
          mydata[which(mydata$Refinery == b[c,2]),390+k] = min_column_extracted[1,]
          #计算减排量
          mydata[which(mydata$Refinery == b[c,2]),2584-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[3,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算成本
          mydata[which(mydata$Refinery == b[c,2]),2125-1+k+as.numeric(min_column_extracted[4,])] = as.numeric(min_column_extracted[2,])*mydata[which(mydata$Refinery == b[c,2]),176-1+k]
          #计算总减排量
          mydata[which(mydata$Refinery == b[c,2]),238-1+k] = mydata[which(mydata$Refinery == b[c,2]),176-1+k]*(mydata[which(mydata$Refinery == b[c,2]),230]+mydata[which(mydata$Refinery == b[c,2]),231]+mydata[which(mydata$Refinery == b[c,2]),232])-(mydata[which(mydata$Refinery == b[c,2]),2584-1+k]+mydata[which(mydata$Refinery == b[c,2]),2635-1+k]+mydata[which(mydata$Refinery == b[c,2]),2686-1+k]+
                                                                                                                                                                                                                                                          mydata[which(mydata$Refinery == b[c,2]),2737-1+k]+mydata[which(mydata$Refinery == b[c,2]),2788-1+k]+mydata[which(mydata$Refinery == b[c,2]),2839-1+k]+mydata[which(mydata$Refinery == b[c,2]),2890-1+k]+
                                                                                                                                                                                                                                                          +mydata[which(mydata$Refinery == b[c,2]),2941-1+k]+mydata[which(mydata$Refinery == b[c,2]),2992-1+k])
          #计算总成本
          mydata[which(mydata$Refinery == b[c,2]),340-1+k] = mydata[which(mydata$Refinery == b[c,2]),2125-1+k]+mydata[which(mydata$Refinery == b[c,2]),2176-1+k]+mydata[which(mydata$Refinery == b[c,2]),2227-1+k]+
            mydata[which(mydata$Refinery == b[c,2]),2278-1+k]+mydata[which(mydata$Refinery == b[c,2]),2329-1+k]+mydata[which(mydata$Refinery == b[c,2]),2380-1+k]+mydata[which(mydata$Refinery == b[c,2]),2431-1+k]+
            +mydata[which(mydata$Refinery == b[c,2]),2482-1+k]+mydata[which(mydata$Refinery == b[c,2]),2533-1+k]
        }
      }
    }
    if(length(b$X)==0){aaa=mydata}else{aaa = mydata[-b$X,]}
    X = aaa[which(aaa[,125+k] > 0),]
    for (x in 1:length(X$Refinery)) {
      #x=1
      if (mydata[which(mydata$Refinery == X[x,2]),12] == 2020+k){
        #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
        #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
        #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
        #总减排成本
        mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = 0
        #减排量
        mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = 0
        mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = 0
        #计算总减排量
        mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
      }else{
        #mydata[which(mydata$Refinery == X[x,2]),237+k] = (aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288])*aaa[which(aaa$Refinery == X[x,2]),175+k]
        mydata[which(mydata$Refinery == X[x,2]),390+k] = "none"
        #mydata[which(mydata$Refinery == X[x,2]),339+k] = 0
        #mydata[which(mydata$Refinery == X[x,2]),791+k] = aaa[which(aaa$Refinery == X[x,2]),791]-aaa[which(aaa$Refinery == X[x,2]),229]+aaa[which(aaa$Refinery == X[x,2]),229]*aaa[which(aaa$Refinery == X[x,2]),288+k]/aaa[which(aaa$Refinery == X[x,2]),288]
        #总减排成本(aaa[which(aaa$Refinery == X[x,2]),2073+k]-aaa[which(aaa$Refinery == X[x,2]),3042+k])
        if(k==1){
          mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = aaa[which(aaa$Refinery == X[x,2]),2124-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = aaa[which(aaa$Refinery == X[x,2]),2175-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = aaa[which(aaa$Refinery == X[x,2]),2226-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = aaa[which(aaa$Refinery == X[x,2]),2277-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = aaa[which(aaa$Refinery == X[x,2]),2328-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = aaa[which(aaa$Refinery == X[x,2]),2379-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = aaa[which(aaa$Refinery == X[x,2]),2430-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = aaa[which(aaa$Refinery == X[x,2]),2481-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = aaa[which(aaa$Refinery == X[x,2]),2532-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          #减排量
          mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = aaa[which(aaa$Refinery == X[x,2]),2583-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = aaa[which(aaa$Refinery == X[x,2]),2634-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = aaa[which(aaa$Refinery == X[x,2]),2685-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = aaa[which(aaa$Refinery == X[x,2]),2736-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = aaa[which(aaa$Refinery == X[x,2]),2787-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = aaa[which(aaa$Refinery == X[x,2]),2838-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = aaa[which(aaa$Refinery == X[x,2]),2889-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = aaa[which(aaa$Refinery == X[x,2]),2940-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = aaa[which(aaa$Refinery == X[x,2]),2991-1+k]/aaa[which(aaa$Refinery == X[x,2]),1047]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        }else{
          mydata[which(mydata$Refinery == X[x,2]),2125-1+k] = aaa[which(aaa$Refinery == X[x,2]),2124-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2176-1+k] = aaa[which(aaa$Refinery == X[x,2]),2175-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]*
            (aaa[which(aaa$Refinery == X[x,2]),2073+k]-aaa[which(aaa$Refinery == X[x,2]),3042+k])/(aaa[which(aaa$Refinery == X[x,2]),2072+k]-aaa[which(aaa$Refinery == X[x,2]),3041+k])
          mydata[which(mydata$Refinery == X[x,2]),2227-1+k] = aaa[which(aaa$Refinery == X[x,2]),2226-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k] = aaa[which(aaa$Refinery == X[x,2]),2277-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2329-1+k] = aaa[which(aaa$Refinery == X[x,2]),2328-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2380-1+k] = aaa[which(aaa$Refinery == X[x,2]),2379-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2431-1+k] = aaa[which(aaa$Refinery == X[x,2]),2430-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2482-1+k] = aaa[which(aaa$Refinery == X[x,2]),2481-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2533-1+k] = aaa[which(aaa$Refinery == X[x,2]),2532-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          #减排量
          mydata[which(mydata$Refinery == X[x,2]),2584-1+k] = aaa[which(aaa$Refinery == X[x,2]),2583-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2635-1+k] = aaa[which(aaa$Refinery == X[x,2]),2634-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2686-1+k] = aaa[which(aaa$Refinery == X[x,2]),2685-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2737-1+k] = aaa[which(aaa$Refinery == X[x,2]),2736-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2788-1+k] = aaa[which(aaa$Refinery == X[x,2]),2787-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2839-1+k] = aaa[which(aaa$Refinery == X[x,2]),2838-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2890-1+k] = aaa[which(aaa$Refinery == X[x,2]),2889-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2941-1+k] = aaa[which(aaa$Refinery == X[x,2]),2940-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
          mydata[which(mydata$Refinery == X[x,2]),2992-1+k] = aaa[which(aaa$Refinery == X[x,2]),2991-1+k]/aaa[which(aaa$Refinery == X[x,2]),174+k]*aaa[which(aaa$Refinery == X[x,2]),175+k]
        }
        #计算总减排量
        mydata[which(mydata$Refinery == X[x,2]),238-1+k] = mydata[which(mydata$Refinery == X[x,2]),176-1+k]*(mydata[which(mydata$Refinery == X[x,2]),230]+mydata[which(mydata$Refinery == X[x,2]),231]+mydata[which(mydata$Refinery == X[x,2]),232])-(mydata[which(mydata$Refinery == X[x,2]),2584-1+k]+mydata[which(mydata$Refinery == X[x,2]),2635-1+k]+mydata[which(mydata$Refinery == X[x,2]),2686-1+k]+
                                                                                                                                                                                                                                                        mydata[which(mydata$Refinery == X[x,2]),2737-1+k]+mydata[which(mydata$Refinery == X[x,2]),2788-1+k]+mydata[which(mydata$Refinery == X[x,2]),2839-1+k]+mydata[which(mydata$Refinery == X[x,2]),2890-1+k]+
                                                                                                                                                                                                                                                        +mydata[which(mydata$Refinery == X[x,2]),2941-1+k]+mydata[which(mydata$Refinery == X[x,2]),2992-1+k])
        #计算总成本
        mydata[which(mydata$Refinery == X[x,2]),340-1+k] = mydata[which(mydata$Refinery == X[x,2]),2125-1+k]+mydata[which(mydata$Refinery == X[x,2]),2176-1+k]+mydata[which(mydata$Refinery == X[x,2]),2227-1+k]+
          mydata[which(mydata$Refinery == X[x,2]),2278-1+k]+mydata[which(mydata$Refinery == X[x,2]),2329-1+k]+mydata[which(mydata$Refinery == X[x,2]),2380-1+k]+mydata[which(mydata$Refinery == X[x,2]),2431-1+k]+
          +mydata[which(mydata$Refinery == X[x,2]),2482-1+k]+mydata[which(mydata$Refinery == X[x,2]),2533-1+k]
      }
    }
  }
  kkkk = sample(1:10000000000,1)
  write.csv(mydata, paste("D:/refinery cost/Sensitivity of ealy biorefinery scenario for economic cost/","AnnouncedPledgesScenario",kkkk,".csv",sep=""))
}
# Set folder path
folder_path <- "D:/refinery cost/Sensitivity of ealy biorefinery scenario for economic cost"

# Loop until the number of files reaches 10000.
while (TRUE) {
  # Get the number of files in the folder
  file_list <- list.files(folder_path)
  file_count <- length(file_list)
  
  if (file_count < 10000) {
    result <- tryCatch({
      # Code that may cause errors
      parLapply(cl,1:XX,func)#######You can set it based on the number of cores on your computer.
    }, error = function(e) {
      # Actions to perform when an error occurs
      cat("An error occurred: ", conditionMessage(e), "\n")
      # Here you can add your desired error handling logic, or choose to skip it.
      z <- NA  # Assign an appropriate value to skip the error
    })
    cat("File count is less than 10000. Continuing with code execution...\n")
    # Continue running other operations
  } else {
    # Exit the loop when the number of files reaches 10,000.
    cat("File count is now 10000. Exiting the loop...\n")
    break
  }
}




#mean and sd of Uncertainty analysis
getwd()
list.files("D:/refinery cost/Uncertainty of ealy biorefinery scenario/", pattern = "*.csv") -> all_input
all_input

library(tidyverse)
folder <- "D:/refinery cost/Uncertainty of ealy biorefinery scenario/"

mydata <- read.csv(
  file.path(folder, all_input[1]),  # 比 "folder/all_input[1]" 更安全
  sep = ",",
  header = TRUE,
  na.strings = ""
)
all_input=all_input[which(all_input != all_input[1])]
排放 = mydata[,177:226]*(mydata[,231]+mydata[,232]+mydata[,233])*365/1000
最终排放 = mydata[,239:288]*365/1000
减排 = 排放-mydata[,239:288]*365/1000
newdata = data.frame(mydata[,c(3,6,8)],排放,最终排放, 减排,mydata[,341:390]*365/1000)
for (filename in all_input){
  mydata<-read.csv(file = paste0("D:/refinery cost/Uncertainty of ealy biorefinery scenario/", filename))
  排放 = mydata[,177:226]*(mydata[,231]+mydata[,232]+mydata[,233])*365/1000
  最终排放 = mydata[,239:288]*365/1000
  减排 = 排放-mydata[,239:288]*365/1000
  newdata1 = data.frame(mydata[,c(3,6,8)],排放,最终排放, 减排,mydata[,341:390]*365/1000)
  newdata = rbind(newdata,newdata1)
}

newdata1 = aggregate(newdata[,c(4:203)],by=list(Refinery = newdata$Refinery),FUN=mean, na.rm = T)
newdata2 = aggregate(newdata[,c(4:203)],by=list(Refinery = newdata$Refinery),FUN=sd, na.rm = T)
newdata3 = data.frame(newdata1,newdata2[,c(2:201)])
write.csv(newdata3, "D:/refinery cost/final uncertainty and sensitivity analysis/Uncertainty of ealy biorefinery scenario1.csv")
情景1 = colSums(newdata3[,c(2:401)])
row_sums <- data.frame(
  sum_2_51    = rowSums(newdata3[,  2: 51], na.rm = TRUE),
  sum_52_101  = rowSums(newdata3[, 52:101], na.rm = TRUE),
  sum_102_151 = rowSums(newdata3[,102:151], na.rm = TRUE),
  sum_152_201 = rowSums(newdata3[,152:201], na.rm = TRUE),
  sum_102_151 = rowSums(newdata3[,202:251], na.rm = TRUE),
  sum_152_201 = rowSums(newdata3[,252:301], na.rm = TRUE),
  sum_102_151 = rowSums(newdata3[,302:351], na.rm = TRUE),
  sum_152_201 = rowSums(newdata3[,352:401], na.rm = TRUE)
)

newdata3 <- cbind(newdata3[1], row_sums)
write.csv(情景1, "D:/refinery cost/final uncertainty and sensitivity analysis/Uncertainty of ealy biorefinery scenario.csv")
write.csv(newdata3, "D:/refinery cost/final uncertainty and sensitivity analysis/plant level Uncertainty of ealy biorefinery scenario.csv")

#mean and sd of Sensitivity analysis for emissions
getwd()
list.files("D:/refinery cost/Sensitivity of ealy biorefinery scenario for emissions/", pattern = "*.csv") -> all_input
all_input

library(tidyverse)
folder <- "D:/refinery cost/Sensitivity of ealy biorefinery scenario for emissions/"

mydata <- read.csv(
  file.path(folder, all_input[1]),  # 比 "folder/all_input[1]" 更安全
  sep = ",",
  header = TRUE,
  na.strings = ""
)
all_input=all_input[which(all_input != all_input[1])]
排放 = mydata[,177:226]*(mydata[,231]+mydata[,232]+mydata[,233])*365/1000
减排 = 排放-mydata[,239:288]*365/1000
newdata = data.frame(mydata[,c(3,6,8)],减排,mydata[,341:390]*365/1000)
for (filename in all_input){
  mydata<-read.csv(file = paste0("D:/refinery cost/Sensitivity of ealy biorefinery scenario for emissions/", filename))
  排放 = mydata[,177:226]*(mydata[,231]+mydata[,232]+mydata[,233])*365/1000
  减排 = 排放-mydata[,239:288]*365/1000
  newdata1 = data.frame(mydata[,c(3,6,8)],减排,mydata[,341:390]*365/1000)
  newdata = rbind(newdata,newdata1)
}

newdata1 = aggregate(newdata[,c(4:103)],by=list(Refinery = newdata$Refinery),FUN=mean, na.rm = T)
newdata2 = aggregate(newdata[,c(4:103)],by=list(Refinery = newdata$Refinery),FUN=sd, na.rm = T)
newdata3 = data.frame(newdata1,newdata2[,c(2:101)])
情景1 = colSums(newdata3[,c(2:201)])
row_sums <- data.frame(
  sum_2_51    = rowSums(newdata3[,  2: 51], na.rm = TRUE),
  sum_52_101  = rowSums(newdata3[, 52:101], na.rm = TRUE),
  sum_102_151 = rowSums(newdata3[,102:151], na.rm = TRUE),
  sum_152_201 = rowSums(newdata3[,152:201], na.rm = TRUE)
)

newdata3 <- cbind(newdata3[1], row_sums)
write.csv(情景1, "D:/refinery cost/final uncertainty and sensitivity analysis/Sensitivity of ealy biorefinery scenario for emissions.csv")
write.csv(newdata3, "D:/refinery cost/final uncertainty and sensitivity analysis/plant level Sensitivity of ealy biorefinery scenario for emissions.csv")

#mean and sd of Sensitivity analysis for retrofitting period
getwd()
list.files("D:/refinery cost/Sensitivity of ealy biorefinery scenario for retrofitting period/", pattern = "*.csv") -> all_input
all_input

library(tidyverse)
folder <- "D:/refinery cost/Sensitivity of ealy biorefinery scenario for retrofitting period/"

mydata <- read.csv(
  file.path(folder, all_input[1]),  # 比 "folder/all_input[1]" 更安全
  sep = ",",
  header = TRUE,
  na.strings = ""
)
all_input=all_input[which(all_input != all_input[1])]
排放 = mydata[,177:226]*(mydata[,231]+mydata[,232]+mydata[,233])*365/1000
减排 = 排放-mydata[,239:288]*365/1000
newdata = data.frame(mydata[,c(3,6,8)],减排,mydata[,341:390]*365/1000)
for (filename in all_input){
  mydata<-read.csv(file = paste0("D:/refinery cost/Sensitivity of ealy biorefinery scenario for retrofitting period/", filename))
  排放 = mydata[,177:226]*(mydata[,231]+mydata[,232]+mydata[,233])*365/1000
  减排 = 排放-mydata[,239:288]*365/1000
  newdata1 = data.frame(mydata[,c(3,6,8)],减排,mydata[,341:390]*365/1000)
  newdata = rbind(newdata,newdata1)
}

newdata1 = aggregate(newdata[,c(4:103)],by=list(Refinery = newdata$Refinery),FUN=mean, na.rm = T)
newdata2 = aggregate(newdata[,c(4:103)],by=list(Refinery = newdata$Refinery),FUN=sd, na.rm = T)
newdata3 = data.frame(newdata1,newdata2[,c(2:101)])
情景1 = colSums(newdata3[,c(2:201)])
row_sums <- data.frame(
  sum_2_51    = rowSums(newdata3[,  2: 51], na.rm = TRUE),
  sum_52_101  = rowSums(newdata3[, 52:101], na.rm = TRUE),
  sum_102_151 = rowSums(newdata3[,102:151], na.rm = TRUE),
  sum_152_201 = rowSums(newdata3[,152:201], na.rm = TRUE)
)

newdata3 <- cbind(newdata3[1], row_sums)
write.csv(情景1, "D:/refinery cost/final uncertainty and sensitivity analysis/Sensitivity of ealy biorefinery scenario for retrofitting period.csv")
write.csv(newdata3, "D:/refinery cost/final uncertainty and sensitivity analysis/plant level Sensitivity of ealy biorefinery scenario for retrofitting period.csv")

#mean and sd of Sensitivity analysis for emission reductions
getwd()
list.files("D:/refinery cost/Sensitivity of ealy biorefinery scenario for emissions reduction/", pattern = "*.csv") -> all_input
all_input

library(tidyverse)
folder <- "D:/refinery cost/Sensitivity of ealy biorefinery scenario for emissions reduction/"

mydata <- read.csv(
  file.path(folder, all_input[1]),  # 比 "folder/all_input[1]" 更安全
  sep = ",",
  header = TRUE,
  na.strings = ""
)
all_input=all_input[which(all_input != all_input[1])]
排放 = mydata[,177:226]*(mydata[,231]+mydata[,232]+mydata[,233])*365/1000
减排 = 排放-mydata[,239:288]*365/1000
newdata = data.frame(mydata[,c(3,6,8)],减排,mydata[,341:390]*365/1000)
for (filename in all_input){
  mydata<-read.csv(file = paste0("D:/refinery cost/Sensitivity of ealy biorefinery scenario for emissions reduction/", filename))
  排放 = mydata[,177:226]*(mydata[,231]+mydata[,232]+mydata[,233])*365/1000
  减排 = 排放-mydata[,239:288]*365/1000
  newdata1 = data.frame(mydata[,c(3,6,8)],减排,mydata[,341:390]*365/1000)
  newdata = rbind(newdata,newdata1)
}

newdata1 = aggregate(newdata[,c(4:103)],by=list(Refinery = newdata$Refinery),FUN=mean, na.rm = T)
newdata2 = aggregate(newdata[,c(4:103)],by=list(Refinery = newdata$Refinery),FUN=sd, na.rm = T)
newdata3 = data.frame(newdata1,newdata2[,c(2:101)])
情景1 = colSums(newdata3[,c(2:201)])
row_sums <- data.frame(
  sum_2_51    = rowSums(newdata3[,  2: 51], na.rm = TRUE),
  sum_52_101  = rowSums(newdata3[, 52:101], na.rm = TRUE),
  sum_102_151 = rowSums(newdata3[,102:151], na.rm = TRUE),
  sum_152_201 = rowSums(newdata3[,152:201], na.rm = TRUE)
)

newdata3 <- cbind(newdata3[1], row_sums)
write.csv(情景1, "D:/refinery cost/final uncertainty and sensitivity analysis/Sensitivity of ealy biorefinery scenario for emissions reduction.csv")
write.csv(newdata3, "D:/refinery cost/final uncertainty and sensitivity analysis/plant level Sensitivity of ealy biorefinery scenario for emissions reduction.csv")


#mean and sd of Sensitivity analysis for economic cost
getwd()
list.files("D:/refinery cost/Sensitivity of ealy biorefinery scenario for economic cost/", pattern = "*.csv") -> all_input
all_input

library(tidyverse)
folder <- "D:/refinery cost/Sensitivity of ealy biorefinery scenario for economic cost/"

mydata <- read.csv(
  file.path(folder, all_input[1]),  # 比 "folder/all_input[1]" 更安全
  sep = ",",
  header = TRUE,
  na.strings = ""
)
all_input=all_input[which(all_input != all_input[1])]
排放 = mydata[,177:226]*(mydata[,231]+mydata[,232]+mydata[,233])*365/1000
减排 = 排放-mydata[,239:288]*365/1000
newdata = data.frame(mydata[,c(3,6,8)],减排,mydata[,341:390]*365/1000)
for (filename in all_input){
  mydata<-read.csv(file = paste0("D:/refinery cost/Sensitivity of ealy biorefinery scenario for economic cost/", filename))
  排放 = mydata[,177:226]*(mydata[,231]+mydata[,232]+mydata[,233])*365/1000
  减排 = 排放-mydata[,239:288]*365/1000
  newdata1 = data.frame(mydata[,c(3,6,8)],减排,mydata[,341:390]*365/1000)
  newdata = rbind(newdata,newdata1)
}

newdata1 = aggregate(newdata[,c(4:103)],by=list(Refinery = newdata$Refinery),FUN=mean, na.rm = T)
newdata2 = aggregate(newdata[,c(4:103)],by=list(Refinery = newdata$Refinery),FUN=sd, na.rm = T)
newdata3 = data.frame(newdata1,newdata2[,c(2:101)])
情景1 = colSums(newdata3[,c(2:201)])
row_sums <- data.frame(
  sum_2_51    = rowSums(newdata3[,  2: 51], na.rm = TRUE),
  sum_52_101  = rowSums(newdata3[, 52:101], na.rm = TRUE),
  sum_102_151 = rowSums(newdata3[,102:151], na.rm = TRUE),
  sum_152_201 = rowSums(newdata3[,152:201], na.rm = TRUE)
)

newdata3 <- cbind(newdata3[1], row_sums)
write.csv(情景1, "D:/refinery cost/final uncertainty and sensitivity analysis/Sensitivity of ealy biorefinery scenario for economic cost.csv")
write.csv(newdata3, "D:/refinery cost/final uncertainty and sensitivity analysis/plant level Sensitivity of ealy biorefinery scenario for economic cost.csv")
