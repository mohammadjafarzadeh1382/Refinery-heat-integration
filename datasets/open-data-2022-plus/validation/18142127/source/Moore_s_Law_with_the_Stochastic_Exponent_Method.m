% copyright Xiangping and Jing, 2020

clear;clc;close all;
year=xlsread('D:/refinery cost/cost data.xlsx','installed_cost', 'A2:A38');
year=floor(year); % ignore the month
price=xlsread('D:/refinery cost/cost data.xlsx','installed_cost', 'C2:C38');
logprice=log(price);
sl=diff(logprice);
z=xlsread('D:/refinery cost/cost data.xlsx','installed_cost', 'B2:B38');
logz = log(z);
startyear=1995;
endyear=2016;
m=endyear-startyear+1;

%% fit the Normal
% mu and sigma
pd_sl= fitdist(sl, 'Normal');
histfit(sl, 5, 'Normal')
%% predict

year_pred = 2021:2070;
delta_t = year_pred - year(end);

% theoretical mu and std
mu_pred = pd_sl.mu * delta_t;
sd_pred = sqrt(pd_sl.sigma^2 * delta_t);

% sample
n = 10000;
sl_mc = normrnd(pd_sl.mu, pd_sl.sigma, [n,length(year_pred)]);
sl_pred = cumsum(sl_mc,2);
price_pred = price(end) * exp(sl_pred);

%% figure: percentiles

price_pred_median = median(price_pred);
price_pred_05th = prctile(price_pred,05);
price_pred_10th = prctile(price_pred,10);
price_pred_50th = prctile(price_pred,50);
price_pred_90th = prctile(price_pred,90);
price_pred_95th = prctile(price_pred,95);
year_all = [year;year_pred'];
price_all_median = [price;price_pred_median'];
price_all_pred_05th = [price;price_pred_05th'];
price_all_pred_10th = [price;price_pred_10th'];
price_all_pred_50th = [price;price_pred_50th'];
price_all_pred_90th = [price;price_pred_90th'];
price_all_pred_95th = [price;price_pred_95th'];

X1=[year_all price_all_median price_all_pred_05th price_all_pred_10th price_all_pred_50th price_all_pred_90th price_all_pred_95th];
xlswrite('D:/refinery cost/Post-combustion CCS at furnaces and boilers.xlsx',X1);

figure
semilogy(year_all,price_all_median,'-')
hold on
semilogy(year, price,'bo')
semilogy(year_pred, price_pred_median,'rx')
semilogy(year_pred, price_pred_05th,'r')
semilogy(year_pred, price_pred_10th,'r')
semilogy(year_pred, price_pred_50th,'r')
semilogy(year_pred, price_pred_90th,'r')
semilogy(year_pred, price_pred_95th,'r')
hold off