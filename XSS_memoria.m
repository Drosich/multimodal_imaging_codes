%% Digital Image Correlation (DIC) software. 1DXSS
clear all
clc

%Load data
numberOfImages = 15; %Number of projections
windowDandT = 2; %Analysis window for transmission and DF
windowDisp = 5; %Anysis window for displacement maps
ROI = [0, 0]; %Top left corner of the ROI
p = 13e-3; %Pixel size in mm
L3 = 330; %Sample-detector distance in mm
s = 2.1e-3; %Step size in the sample plane in mm
sampleImages = zeros(844,2000,numberOfImages);
noSampleImages = zeros(844,2000,numberOfImages);
%Auxiliar array for the image reconstruction. Sample
auxArray = zeros(2*windowDisp+1,numberOfImages); 
%Auxiliar array for the image reconstruction. Reference
auxArray_0 = zeros(2*windowDisp+1,numberOfImages);
auxArray_DandT = zeros(2*windowDandT+1,numberOfImages);
auxArray_0_DandT = zeros(2*windowDandT+1,numberOfImages);
for i = 1:1:numberOfImages
    sampleImages(:,:,i) = imread(strcat('D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\12122022\CORREGIDOS\DATOS ALINEADOS\meanSampleImagesNorm_',int2str(i-1),'.tif'));
    noSampleImages(:,:,i) = imread(strcat('D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\12122022\CORREGIDOS\DATOS ALINEADOS\meanSpeckleImagesNorm_',int2str(i-1),'.tif'));
end
noSampleImages = im2double(noSampleImages);
sampleImages = im2double(sampleImages);

for m = 1:numberOfImages
    for i = 1:844
        for j = 1:2000
            if isnan(noSampleImages(i,j,m))
                noSampleImages(i,j,m) = 0;
            end
            if isnan(sampleImages(i,j,m))
                sampleImages(i,j,m) = 0;
            end
        end
    end
end


%% Transmission and dark-field images calculation (1DXSS)
T = zeros(844-2*windowDandT,2000-2*windowDandT); %#ok<PREALL> 
D = zeros(844-2*windowDandT,2000-2*windowDandT); %#ok<PREALL> 
I = zeros(844-2*windowDandT,2000-2*windowDandT); 
I_0 = zeros(844-2*windowDandT,2000-2*windowDandT); 
deltaI = zeros(844-2*windowDandT,2000-2*windowDandT); 
deltaI_0 = zeros(844-2*windowDandT,2000-2*windowDandT); 

for i = (1+windowDandT):1:(844-(windowDandT))
    for j = (1+windowDandT):1:(2000-(windowDandT))
        for m = 1:1:numberOfImages
            auxArray_DandT(:,m) = sampleImages([(ROI(1)+i)-windowDandT:...
                (ROI(1)+i)+windowDandT],ROI(2)+j,m);
            auxArray_0_DandT(:,m) = noSampleImages([(ROI(1)+i)-windowDandT:...
                (ROI(1)+i)+windowDandT],ROI(2)+j,m);
        end
        I(i,j) = mean2(auxArray_DandT);
        I_0(i,j) = mean2(auxArray_0_DandT);
        deltaI(i,j) = std2(auxArray_DandT);
        deltaI_0(i,j) = std2(auxArray_0_DandT);
    end
end
T = I./I_0; %Transmission signal
D = (1./T).*(deltaI./deltaI_0); %DF signal
%%
figure;
subplot(1,2,1)
imshow(T,[]);title('Transmission signal');
subplot(1,2,2)
imshow(D);title('Dark-field signal');
%% Speckle displacement maps calculation (1DXSS)
dispX = zeros(844-2*windowDisp,2000-2*windowDisp); 
dispY = zeros(844-2*windowDisp,2000-2*windowDisp); 
dispTotal = zeros(844-2*windowDisp,2000-2*windowDisp); 

for i = (1+windowDisp):1:(844-(windowDisp))
   for j = (1+windowDisp):1:(2000-(windowDisp))
       for m = 1:1:numberOfImages
           auxArray(:,m) = sampleImages([(ROI(1)+i)-windowDisp:...
               (ROI(1)+i)+windowDisp],ROI(2)+j,m);
           auxArray_0(:,m) = noSampleImages([(ROI(1)+i)-windowDisp:...
               (ROI(1)+i)+windowDisp],ROI(2)+j,m); 
       end
       c1 = normxcorr2(auxArray_0,auxArray_0);
       c2 = normxcorr2(auxArray,auxArray_0);
       [maxrow1,maxcol1] = find(c1 == max(c1(:)));
       [maxrow2,maxcol2] = find(c2 == max(c2(:)));
       dispY(i,j) = maxrow1(1,1)-maxrow2(1,1);
       dispX(i,j) = maxcol1(1,1)-maxcol2(1,1);
       dispTotal(i,j) = sqrt((dispX(i,j))^2 + (dispY(i,j))^2);
    end
end    

%Convert to refraction angle
alphaX = dispX.*s./L3;
alphaY = dispY.*p./L3;

figure;
imshow(dispX,[])
figure;
imshow(dispY,[])
%%
figure(22)
%t = tiledlayout(2,2,'TileSpacing','Compact','Padding','Compact');
nexttile(2)
imshow(alphaY.*bmask,[])
%title('1DXSS','interpreter','latex')