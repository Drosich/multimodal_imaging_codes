%% Digital Image Correlation (DIC) software.
clc
clear all

%Load data
samplePath = 'D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\MAMA\proyecciones\MUESTRA_MAMA.tif';
refPath = 'D:\MASTER\SEGUNDO CUATRIMESTRE\TFM\Paper\mayo2023\CORREGIDOS\specklePos1.tif';

sampleInfo = imfinfo(samplePath);
refInfo = imfinfo(refPath);

imH = refInfo.Height;
imW = refInfo.Width;

sampleImage = imread(samplePath);
noSampleImage = imread(refPath);

sampleImage = im2double(sampleImage);
noSampleImage = im2double(noSampleImage);

noSampleImage(isnan(noSampleImage)) = 0;
noSampleImage(isinf(noSampleImage)) = 0;

% % Wiener deconvolution filter in an attempt to enhance the speckle
% % visibility. TO DO: measure system's Modulation Transfer Function (MTF)
% 
% PSF = fspecial("gaussian",[2048 2048],3);
% noSampleImage_deconv = deconvwnr(noSampleImage,PSF,50*std2(noSampleImage)/mean(noSampleImage,"all"));
% imshowpair(noSampleImage,noSampleImage_deconv,"montage")
% imtool(noSampleImage_deconv)

%% Visibility map.
% Visibility is calculated at each pixel using a window of size w centered
% at each pixel. Here visibility is defined as v = STD/MEAN. [1]
%
% REFS:
% [1] M.-C. Zdora, I. Zanette, T. Walker, N. W. Phillips, R. Smith, H. Deyhle, S. Ahmed, 
% and P. Thibault, "X-ray phase imaging with the unified modulated pattern analysis 
% of near-field speckles at a laboratory source," Appl. Opt. 59, 2270-2275
% (2020).

w = 150;
visMap = zeros(imH - 2*round(w/2), imW -2*round(w/2) );

y = 1;
for i = (1 + round(w/2)):1:(imH - round(w/2))
    x = 1;
    for j = (1 + round(w/2)):1:(imW - round(w/2))
        media = mean(noSampleImage((i-round(w/2)):(i+round(w/2)),...
            (j-round(w/2)):(j+round(w/2))),"all");
        desv_est =  std2(noSampleImage((i-round(w/2)):(i+round(w/2)),(j-round(w/2))...
            :(j+round(w/2))));
        visLocal = desv_est/media;
        visMap(y,x) =  visLocal;
            x = x + 1;
    end
    y = y + 1;
end

imshow(visMap,[]); colormap HSV; colorbar
title("VISIBILITY MAP")
v_mean = mean(visMap,"all");
v_error = std2(visMap);
%% Phase contrast image
% Retrieval of the phase contrast image based on geometrical flow
% considerations [1]. UNDER CONSTRUCTION, NOT RELIABLE YET.
%
% REFS:
% [1] arXiv:1808.00456

fftDif = fft2(sampleImage - noSampleImage);
fftDif_div_fcoord_x = zeros(2048,2048);
fftDif_div_fcoord_y = zeros(2048,2048);
for i = 1:1:length(noSampleImage)
    for j = 1:1:length(noSampleImage)
        fftDif_div_fcoord_x(i,j) = (2*pi/i).*fftDif(i,j)./((2*pi/i).^2 + (2*pi/j).^2);
        fftDif_div_fcoord_y(i,j) = (2*pi/j).*fftDif(i,j)./((2*pi/i).^2 + (2*pi/j).^2);
    end
end

d_x = ifft2(fftDif_div_fcoord_x);
d_y = ifft2(fftDif_div_fcoord_y);

dispYGrad = d_y./600;
dispXGrad = d_x./600;
phaseSum = dispXGrad + 1i*dispYGrad;
phaseSum = fft2(phaseSum);
k = 2*pi/0.044e-6;
Z = 600;
for i = 1:1:512
    for j = 1:1:512
        phase(i,j) =  phaseSum(i,j)/((1i*j + i));
    end
end

phase = ifft2(phase);
imshow(phase,[])

%% Speckle size estimation
% Estimates the speckle size using two methods. One based on the 2D
% normalized autocovariance function of the speckle pattern [1] and the
% other based on the normalized autocorrelation function [2]. At some point
% the FWHM of a certain peak has to be calculated. This peak is
% interpolated using function FWHM [3].
%
% REFS:
% [1] Y. Piederrière, F. Boulvert, J. Cariou, B. Le Jeune, Y. Guern, and G. Le Brun, 
% "Backscattered speckle size as a function of polarization: influence of particle-size 
% and -concentration," Opt. Express 13, 5030-5039 (2005).
% [2] Chicea, D. (2007). Speckle size, intensity and contrast measurement application 
% in micron-size particle concentration assessment. The European Physical Journal
% - Applied Physics, 40(3), 305-310. doi:10.1051/epjap:2007163.
% [3] https://es.mathworks.com/matlabcentral/fileexchange/10590-fwhm

% Define top-left corner of the ROI
ROI = [0 0];

%Normalized autocorrelation function method
%  A = zeros(1000,1024);
%  A_mean = zeros(1,1000);
%  for j = 1:1:1024
%    for i = 1:1:1000
%        A(i,j) = mean2(noSampleImage(:,j).*noSampleImage(:,j+i))./(mean2(noSampleImage(:,j).*noSampleImage(:,j)));
%    end
% end
%  for i = 1:1:1000
%   A_mean(i) = mean2(A(i,:));
% end

%Normalized autocovariance function method
% imagen = noSampleImage([ROI(1):ROI(1)+999],[ROI(2):ROI(2)+999]);
%  autocov = ((ifftshift(ifft2(abs(fft2(imagen)).^2)))./...
%     (1000^2)-(mean2(imagen)).^2)./(mean2((imagen).^2) - (mean2(imagen)).^2);
%  figure;
%  plot(linspace(0,1000,1000)',(autocov(:,((length(autocov))/2 + 1))))
%  speckleSize = fwhm(linspace(0,1000,1000)',autocov(:,((length(autocov))/2 + 1)))

%% Transmission and dark-field image calculation.
% This is performed by simply taking mean and std values inside the
% analysis window [1,2]. WE ARE STILL NOT SURE IF THESE CALCULATIONS ARE
% MEANINGFUL AT ALL. 
%
% T = MEAN(I) / MEAN(I_0)
% D = V(I) / V(I_0) = (1/T) * (STD(I)/STD(I_0))
%
% REFS
% [1] M.-C. Zdora, "State of the art of X-ray speckle-based phase-contrast and dark-field imaging,"
% J. Imaging 4(5), 60 (2018).
% [2] S. Bérujon, H.Wang, and K. Sawhney, "X-ray multimodal imaging using a random-phase object,"
% Phys. Rev. A 86(6), 063813 (2012a). 3, 20, 28, 29, 98, 106, 108, 109, 111, 113, 114, 115, 122,
% 123, 129, 130, 131, 147, 152, 173

%Define half of the window size. The size of the window will be 2*w + 1
w = 2;
T = zeros(1568-2*w,1648-2*w);%zeros(length((1 + round(w/2)):1:(imH - round(w/2))),length((1 + round(w/2)):1:(imW - round(w/2))));
D = zeros(1568-2*w,1648-2*w);
num = zeros(1568-2*w,1648-2*w);
den = zeros(1568-2*w,1648-2*w);
y = 1;
x = 1;
for i = (1 + w):1:(1568 - w - 1)
    x = 1;
    for j = (1 + w):1:(1648 - w - 1)
        I = mean2(sampleImage([(ROI(1)+i)-w:(ROI(1)+i)+w],...
            [(ROI(2)+j)-w:(ROI(2)+j)+w]));
        I_o = mean2(noSampleImage([(ROI(1)+i)-w:(ROI(1)+i)+w],...
            [(ROI(2)+j)-w:(ROI(2)+j)+w])); 
        deltaI = std2(sampleImage([(ROI(1)+i)-w:(ROI(1)+i)+w],...
            [(ROI(2)+j)-w:(ROI(2)+j)+w]));
        deltaI_o = std2(noSampleImage([(ROI(1)+i)-w:(ROI(1)+i)+w],...
            [(ROI(2)+j)-w:(ROI(2)+j)+w]));
        T(y,x) = I/I_o; %Transmission signal
        D(y,x) = deltaI/deltaI_o; %DF signal (Without compensating T)
        num(y,x) = deltaI/I;
        den(y,x) = deltaI_o/I_o;
        x = x + 1;
    end
    y = y + 1;
end
D_norm = (1./T).*(D); %DF signal

figure
imshow(T,[]);
title("TRANSMISSION IMAGE")
figure 
imtool(D_norm);
title("DARK FIELD IMAGE")

%% SAVE RESULTS AS TIFF
% DO BE CAREFUL WHEN USING THIS FUNCTION. Information loss may occur since it 
% seems to compress the image before saving.
%
% REFS
% https://es.mathworks.com/matlabcentral/fileexchange/35684-multipage-tiff-stack

disp('32 bit single, grayscale image');
%clear options;
saveastiff(D_norm, 'D_940.tif');
saveastiff(T,'T_940.tif');

%% Speckle displacement maps calculation (XST)
ADim = 24; %Window size in which the displacements are searched
tepDim = 5; %Analysis window
p = 13e-3; %Pixel size in mm
L3 = 161; %Sample-detector distance in mm
dispX = zeros(844-2*ADim,2000-2*ADim);
dispY = zeros(844-2*ADim,2000-2*ADim);
dispTotal = zeros(844-2*ADim,2000-2*ADim);
for i = (1+ADim):1:(844-ADim)
    progress = 100*(i/length(1:1:1361));
    disp(string(progress) + "% completed.")
    for j = (1+ADim):1:(2000-(ADim))
        c1 = normxcorr2(noSampleImage([(ROI(1)+i)-tepDim:(ROI(1)+i)+tepDim],...
            [(ROI(2)+j)-tepDim:(ROI(2)+j)+tepDim]),sampleImage([(ROI(1)+i)-ADim:...
            (ROI(1)+i)+ADim],[(ROI(2)+j)-ADim:(ROI(2)+j)+ADim]));
        c2 = normxcorr2(noSampleImage([(ROI(1)+i)-tepDim:(ROI(1)+i)+tepDim],...
            [(ROI(2)+j)-tepDim:(ROI(2)+j)+tepDim]),noSampleImage([(ROI(1)+i)-ADim...
            :(ROI(1)+i)+ADim],[(ROI(2)+j)-ADim:(ROI(2)+j)+ADim]));
            [maxrow1,maxcol1] = find(c1 == max(c1(:)));
            [maxrow2,maxcol2] = find(c2 == max(c2(:)));
            dispY(i,j) = maxrow1-maxrow2;
            dispX(i,j) = maxcol1-maxcol2;
            dispTotal(i,j) = sqrt((dispX(i,j))^2 + (dispY(i,j))^2);
            corrCoef(i,j) = max(c1(:));
    end
end

%Convert to refraction angle
alphaY = dispY.*p./L3;
alphaX = dispX.*p./L3;
figure;
imshow(dispX,[]);title('$\alpha_x$/rad','interpreter','latex');colorbar;
figure;
imshow(dispY,[]);title('$\alpha_y$/rad','interpreter','latex');colorbar;

%% END OF SCRIPT. ONLY AUXILIARY FUNCTIONS AHEAD!
%%
function width = fwhm(x,y)
% function width = fwhm(x,y)
%
% Full-Width at Half-Maximum (FWHM) of the waveform y(x)
% and its polarity.
% The FWHM result in 'width' will be in units of 'x'
%
%
% Rev 1.2, April 2006 (Patrick Egan)
y = y / max(y);
N = length(y);
lev50 = 0.5;
if y(1) < lev50                  % find index of center (max or min) of pulse
    [garbage,centerindex]=max(y);
    Pol = +1;
    disp('Pulse Polarity = Positive')
else
    [garbage,centerindex]=min(y);
    Pol = -1;
    disp('Pulse Polarity = Negative')
end
i = 2;
while sign(y(i)-lev50) == sign(y(i-1)-lev50)
    i = i+1;
end                                   %first crossing is between v(i-1) & v(i)
interp = (lev50-y(i-1)) / (y(i)-y(i-1));
tlead = x(i-1) + interp*(x(i)-x(i-1));
i = centerindex+1;                    %start search for next crossing at center
while ((sign(y(i)-lev50) == sign(y(i-1)-lev50)) & (i <= N-1))
    i = i+1;
end
if i ~= N
    Ptype = 1;  
    disp('Pulse is Impulse or Rectangular with 2 edges')
    interp = (lev50-y(i-1)) / (y(i)-y(i-1));
    ttrail = x(i-1) + interp*(x(i)-x(i-1));
    width = ttrail - tlead;
else
    Ptype = 2; 
    disp('Step-Like Pulse, no second edge')
    ttrail = NaN;
    width = NaN;
end
end
%%
function oimg = loadtiff(path)
% Copyright (c) 2012, YoonOh Tak
% All rights reserved.
% 
% Redistribution and use in source and binary forms, with or without 
% modification, are permitted provided that the following conditions are 
% met:
% 
%     * Redistributions of source code must retain the above copyright 
%       notice, this list of conditions and the following disclaimer.
%     * Redistributions in binary form must reproduce the above copyright 
%       notice, this list of conditions and the following disclaimer in 
%       the documentation and/or other materials provided with the distribution
%     * Neither the name of the Gwangju Institute of Science and Technology (GIST), Republic of Korea nor the names 
%       of its contributors may be used to endorse or promote products derived 
%       from this software without specific prior written permission.
%       
% THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" 
% AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE 
% IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE 
% ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE 
% LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR 
% CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF 
% SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS 
% INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN 
% CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) 
% ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE 
% POSSIBILITY OF SUCH DAMAGE.
tStart = tic;
warn_old = warning('off', 'all'); % To ignore unknown TIFF tag.
%% Check directory and file existence
path_parent = pwd;
[pathstr, ~, ~] = fileparts(path);
if ~isempty(pathstr) && ~exist(pathstr, 'dir')
    error 'Directory is not exist.';
end
if ~exist(path, 'file')
    error 'File is not exist.';
end
%% Open file
file_opening_error_count = 0;
while ~exist('tiff', 'var')
    try
        tiff = Tiff(path, 'r');
    catch
        file_opening_error_count = file_opening_error_count + 1;
        pause(0.1);
        if file_opening_error_count > 5 % automatically retry to open for 5 times.
            reply = input('Failed to open the file. Do you wish to retry? Y/n: ', 's');
            if isempty(reply) || any(upper(reply) == 'Y')
                file_opening_error_count = 0;
            else
                error(['Failed to open the file ''' path '''.']);
            end
        end
    end
end
%% Load image information
tfl = 0; % Total frame length
tcl = 1; % Total cell length
while true
    try
        tfl = tfl + 1; % Increase frame count
        iinfo(tfl).w       = tiff.getTag('ImageWidth');
        iinfo(tfl).h       = tiff.getTag('ImageLength');
        iinfo(tfl).spp     = tiff.getTag('SamplesPerPixel');
        iinfo(tfl).bps     = tiff.getTag('BitsPerSample');
        iinfo(tfl).color   = iinfo(tfl).spp > 2; % Grayscale: 1(real number) or 2(complex number), Color: 3(rgb), 4(rgba), 6(rgb, complex number), or 8(rgba, complex number)
        iinfo(tfl).complex = any(iinfo(tfl).spp == [2 6 8]);
        if tiff.getTag('Photometric') == Tiff.Photometric.Palette
            disp('Warning: Palette information has been removed.');
        end
    catch
        error 'Failed to load image';
    end
    
    %% Sample format
    switch tiff.getTag('SampleFormat')
        % Unsupported Matlab data type: char, logical, cell, struct, function_handle, class.
        case Tiff.SampleFormat.UInt
            switch tiff.getTag('BitsPerSample')
                case 8
                    iinfo(tfl).sf = 'uint8';
                case 16
                    iinfo(tfl).sf = 'uint16';
                case 32
                    iinfo(tfl).sf = 'uint32';
            end
        case Tiff.SampleFormat.Int
            switch tiff.getTag('BitsPerSample')
                case 8
                    iinfo(tfl).sf = 'int8';
                case 16
                    iinfo(tfl).sf = 'int16';
                case 32
                    iinfo(tfl).sf = 'int32';
            end
        case Tiff.SampleFormat.IEEEFP
            switch tiff.getTag('BitsPerSample')
                case 32
                    iinfo(tfl).sf = 'single';
                case 64
                    iinfo(tfl).sf = 'double';
            end
        otherwise
            % (Unsupported)Void, ComplexInt, ComplexIEEEFP
            error 'Unsupported Matlab data type. (char, logical, cell, struct, function_handle, class)';
    end
    if tfl > 1
        % If tag information is changed, make a new cell
        if iinfo(tfl-1).w ~= iinfo(tfl).w || ...
            iinfo(tfl-1).h ~= iinfo(tfl).h || ...
            iinfo(tfl-1).spp ~= iinfo(tfl).spp || ...
            any(iinfo(tfl-1).sf ~= iinfo(tfl).sf) || ...
            iinfo(tfl-1).color ~= iinfo(tfl).color || ...
            iinfo(tfl-1).complex ~= iinfo(tfl).complex
            tcl = tcl + 1; % Increase cell count
            iinfo(tfl).fid = 1; % First frame of this cell
        else
            iinfo(tfl).fid = iinfo(tfl-1).fid + 1;
        end
    else
        iinfo(tfl).fid = 1; % Very first frame of this file
    end
    iinfo(tfl).cid = tcl; % Cell number of this frame
    
    if tiff.lastDirectory(), break; end;
    tiff.nextDirectory();
end
%% Load image data
if tcl == 1 % simple image (no cell)
    if ~iinfo(tfl).color
       oimg = zeros(iinfo(tfl).h,iinfo(tfl).w,iinfo(tfl).fid, iinfo(tfl).sf); % Grayscale image
    else
       oimg = zeros(iinfo(tfl).h,iinfo(tfl).w,iinfo(tfl).spp,iinfo(tfl).fid, iinfo(tfl).sf); % Color image
    end
    for tfl = 1:tfl
        tiff.setDirectory(tfl);
        temp = tiff.read();
        if iinfo(tfl).complex
            temp = temp(:,:,1:2:end-1,:) + temp(:,:,2:2:end,:)*1i;
        end
        if ~iinfo(tfl).color
            oimg(:,:,iinfo(tfl).fid) = temp; % Grayscale image
        else
            oimg(:,:,:,iinfo(tfl).fid) = temp; % Color image
        end
    end
else % multiple image (multiple cell)
    oimg = cell(tcl, 1);
    for tfl = 1:tfl
        tiff.setDirectory(tfl);
        temp = tiff.read();
        if iinfo(tfl).complex
            temp = temp(:,:,1:2:end-1,:) + temp(:,:,2:2:end,:)*1i;
        end
        if ~iinfo(tfl).color
            oimg{iinfo(tfl).cid}(:,:,iinfo(tfl).fid) = temp; % Grayscale image
        else
            oimg{iinfo(tfl).cid}(:,:,:,iinfo(tfl).fid) = temp; % Color image
        end
    end
end
%% Close file
tiff.close();
cd(path_parent);
warning(warn_old);
display(sprintf('The file was loaded successfully. Elapsed time : %.3f s.', toc(tStart)));
end
function res = saveastiff(data, path, options)
% options.color
%   : true or FALSE
%   : If this is true, third dimension should be 3 and the data is saved as a color image.
% options.compress
%   : 'no', 'lzw', 'jpeg' or 'adobe'.
%     Compression type.
%       'no'    : Uncompressed(Default)
%       'lzw'   : lossless LZW
%       'jpeg'  : lossy JPEG (When using JPEG compression, ImageWidth,
%                 ImageLength, and RowsPerStrip must be multiples of 16.)
%       'adobe' : lossless Adobe-style
% options.jpegquality
%   : JPEG compression qualtiy. A value between 1 and 100
% options.message
%   : TRUE or false.
%     If this is false, all messages are skipped. 
% options.append
%   : true or FALSE
%     If path is exist, the data is appended to an existing file.
%     If path is not exist, this options is ignored.
% options.overwrite
%   : true or FALSE
%     Overwrite to an existing file.
% options.big 
%   : true or FALSE, 
%     Use 64 bit addressing and allows for files > 4GB
% 
% Defalut value of 'options' is
%     options.color     = false;
%     options.compress  = 'no';
%     options.message   = true;
%     options.append    = false;
%     options.overwrite = false;
%     options.big       = false;
% 
% res : Return value. It is 0 when the function is finished with no error.
%       If an error is occured in the function, it will have a positive
%       number (error code).
%
% Copyright (c) 2012, YoonOh Tak
% All rights reserved.
% 
% Redistribution and use in source and binary forms, with or without 
% modification, are permitted provided that the following conditions are 
% met:
% 
%     * Redistributions of source code must retain the above copyright 
%       notice, this list of conditions and the following disclaimer.
%     * Redistributions in binary form must reproduce the above copyright 
%       notice, this list of conditions and the following disclaimer in 
%       the documentation and/or other materials provided with the distribution
%     * Neither the name of the Gwangju Institute of Science and Technology (GIST), Republic of Korea nor the names 
%       of its contributors may be used to endorse or promote products derived 
%       from this software without specific prior written permission.
%       
% THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" 
% AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE 
% IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE 
% ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE 
% LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR 
% CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF 
% SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS 
% INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN 
% CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) 
% ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE 
% POSSIBILITY OF SUCH DAMAGE.
tStart = tic;
errcode = 0;
try
%% Init options parameter    
if nargin < 3 % Use default options
    options.color = false;
    options.compress = 'no';
    options.message = true;
    options.append = false;
    options.overwrite = false;
end
if ~isfield(options, 'message'),   options.message   = true; end
if ~isfield(options, 'append'),    options.append    = false; end
if ~isfield(options, 'compress'),  options.compress  = 'no';  end
if ~isfield(options, 'color'),     options.color     = false; end
if ~isfield(options, 'overwrite'), options.overwrite = false; end
if  isfield(options, 'big') == 0,  options.big       = false; end
switch class(data)
    case {'uint8', 'uint16', 'uint32', 'int8', 'int16', 'int32', 'single', 'double', 'uint64', 'int64'}
    otherwise
        errcode = 5; assert(false);
end
if isempty(data), errcode = 1; assert(false); end
if (options.color == false && ndims(data) > 3) || ...
   (options.color == true && ndims(data) > 4)
    % Maximum dimension of a grayscale image is 3 of [height, width, frame]
    % Maximum dimension of a color image is 4 of [height, width, color, frame]
    errcode = 2; assert(false);
end
%% Get image informations
% http://www.awaresystems.be/imaging/tiff/tifftags/photometricinterpretation.html
if ~options.color
    if ndims(data) >= 4, errcode = 2; assert(false); end;
    [height, width, depth] = size(data);
    tagstruct.Photometric = Tiff.Photometric.MinIsBlack;
%     tagstruct.Photometric = Tiff.Photometric.MinIsWhite;
%     tagstruct.Photometric = Tiff.Photometric.Mask;
%     tagstruct.Photometric = Tiff.Photometric.Separated;
else
    if ndims(data) >= 5, errcode = 2; assert(false); end;
    [height, width, cc, depth] = size(data); % cc: color channels. 3: rgb, 4: rgb with alpha channel
    if cc ~= 3 && cc ~= 4, errcode = 3; assert(false); end;
    tagstruct.Photometric = Tiff.Photometric.RGB;
%     tagstruct.Photometric = Tiff.Photometric.CIELab;
%     tagstruct.Photometric = Tiff.Photometric.ICCLab;
%     tagstruct.Photometric = Tiff.Photometric.ITULab;
%     (Unsupported)tagstruct.Photometric = Tiff.Photometric.Palette;
%     (Unsupported)tagstruct.Photometric = Tiff.Photometric.YCbCr;
end
tagstruct.ImageLength = height;
tagstruct.ImageWidth = width;
tagstruct.PlanarConfiguration = Tiff.PlanarConfiguration.Chunky; % (RGB RGB,RGB RGB,RGB RGB), http://www.awaresystems.be/imaging/tiff/tifftags/planarconfiguration.html
% (Unsupported)tagstruct.PlanarConfiguration = Tiff.PlanarConfiguration.Separate; % (RRR RRR, GGG GGG, BBB BBB), % http://www.awaresystems.be/imaging/tiff/tifftags/planarconfiguration.html
%% Complex number
% http://www.awaresystems.be/imaging/tiff/tifftags/samplesperpixel.html
if ~options.color && isreal(data) % Grayscale image with real numbers
    tagstruct.SamplesPerPixel = 1;
    data = reshape(data, height, width, 1, depth);
elseif ~options.color && ~isreal(data) % Grayscale image with complex numbers
    tagstruct.SamplesPerPixel = 2;
    data = reshape([real(data) imag(data)], height, width, 2, depth);
elseif options.color && isreal(data) % Color image with real numbers
    tagstruct.SamplesPerPixel = cc;
    if cc == 4
        tagstruct.ExtraSamples = Tiff.ExtraSamples.AssociatedAlpha; % The forth channel is alpha channel
    end
    data = reshape(data, height, width, cc, depth);
elseif options.color && ~isreal(data) % Color image with complex numbers
    tagstruct.SamplesPerPixel = cc * 2;
    if cc == 3
        tagstruct.ExtraSamples = repmat(Tiff.ExtraSamples.Unspecified, 1, 3); % 3(real)+3(imag) = 6 = 3(rgb) + 3(Extra)
    else
        tagstruct.ExtraSamples = repmat(Tiff.ExtraSamples.Unspecified, 1, 5); % 4(real)+4(imag) = 8 = 3(rgb) + 5(Extra)
    end
    data = reshape([real(data) imag(data)], height, width, cc*2, depth);
end
%% Image compression
% http://www.awaresystems.be/imaging/tiff/tifftags/compression.html
switch lower(options.compress)
    case 'no'
        tagstruct.Compression = Tiff.Compression.None;
    case 'lzw'
        tagstruct.Compression = Tiff.Compression.LZW;
    case {'jpeg', 7}
        tagstruct.Compression = Tiff.Compression.JPEG;
        if mod(height, 16) ~= 0 || mod(width, 16) ~= 0
            tagstruct.Compression = Tiff.Compression.AdobeDeflate;
            disp('Warning: Image width and height must be multiples of 16 when using JPEG compression. The compression method has been automatically changed to AdobeDeflate.')
        else
            if isfield(options, 'jpegquality') && 1 <= options.jpegquality && options.jpegquality <= 100
                tagstruct.JPEGQuality = options.jpegquality;
            end
        end
    case 'adobe'
        tagstruct.Compression = Tiff.Compression.AdobeDeflate;
    otherwise
        % Use tag nubmer in http://www.awaresystems.be/imaging/tiff/tifftags/compression.html
        tagstruct.Compression = options.compress;
end
%% Sample format
% http://www.awaresystems.be/imaging/tiff/tifftags/sampleformat.html
switch class(data)
    % Unsupported Matlab data type: char, logical, cell, struct, function_handle, class.
    case {'uint8', 'uint16', 'uint32'}
        tagstruct.SampleFormat = Tiff.SampleFormat.UInt;
    case {'int8', 'int16', 'int32'}
        tagstruct.SampleFormat = Tiff.SampleFormat.Int;
        if options.color
            errcode = 4; assert(false);
        end
    case {'uint64', 'int64'}
        tagstruct.SampleFormat = Tiff.SampleFormat.IEEEFP;
        data = double(data);
    case {'single', 'double'}
        tagstruct.SampleFormat = Tiff.SampleFormat.IEEEFP;
    otherwise
        % (Unsupported)Void, ComplexInt, ComplexIEEEFP
        errcode = 5; assert(false);
end
%% Bits per sample
% http://www.awaresystems.be/imaging/tiff/tifftags/bitspersample.html
switch class(data)
    case {'uint8', 'int8'}
        tagstruct.BitsPerSample = 8;
    case {'uint16', 'int16'}
        tagstruct.BitsPerSample = 16;
    case {'uint32', 'int32'}
        tagstruct.BitsPerSample = 32;
    case {'single'}
        tagstruct.BitsPerSample = 32;
    case {'double', 'uint64', 'int64'}
        tagstruct.BitsPerSample = 64;
    otherwise
        errcode = 5; assert(false);
end
%% Rows per strip
tagstruct.RowsPerStrip = 512; % http://www.awaresystems.be/imaging/tiff/tifftags/rowsperstrip.html
%% Overwrite check
if exist(path, 'file') && ~options.append
    if ~options.overwrite
        errcode = 6; assert(false);
    end
end
%% Save path configuration
path_parent = pwd;
[pathstr, fname, fext] = fileparts(path);
if ~isempty(pathstr)
    if ~exist(pathstr, 'dir')
        mkdir(pathstr);
    end
    cd(pathstr);
end
%% Write image data to a file
file_opening_error_count = 0;
while ~exist('tfile', 'var')
    try
        if ~options.append % Make a new file
            s=whos('data');
            if s.bytes > 2^32-1 || options.big
                tfile = Tiff([fname, fext], 'w8'); % Big Tiff file
            else
                tfile = Tiff([fname, fext], 'w');
            end
        else
            if ~exist([fname, fext], 'file') % Make a new file
                s=whos('data');
                if s.bytes > 2^32-1 || options.big
                    tfile = Tiff([fname, fext], 'w8'); % Big Tiff file
                else
                    tfile = Tiff([fname, fext], 'w');
                end
            else % Append to an existing file
                tfile = Tiff([fname, fext], 'r+');
                while ~tfile.lastDirectory(); % Append a new image to the last directory of an exiting file
                    tfile.nextDirectory();
                end
                tfile.writeDirectory();
            end
        end
    catch
        file_opening_error_count = file_opening_error_count + 1;
        pause(0.1);
        if file_opening_error_count > 5 % automatically retry to open for 5 times.
            reply = input('Failed to open the file. Do you wish to retry? Y/n: ', 's');
            if isempty(reply) || any(upper(reply) == 'Y')
                file_opening_error_count = 0;
            else
                errcode = 7;
                assert(false);
            end
        end
    end
end
for d = 1:depth
    tfile.setTag(tagstruct);
    tfile.write(data(:, :, :, d));
    if d ~= depth
       tfile.writeDirectory();
    end
end
tfile.close();
if exist('path_parent', 'var'), cd(path_parent); end
tElapsed = toc(tStart);
if options.message
    display(sprintf('The file was saved successfully. Elapsed time : %.3f s.', tElapsed));
end
catch exception
%% Exception management
    if exist('tfile', 'var'), tfile.close(); end
    switch errcode
        case 1
            if options.message, error '''data'' is empty.'; end;
        case 2
            if options.message, error 'Data dimension is too large.'; end;
        case 3
            if options.message, error 'Third dimesion (color depth) should be 3 or 4.'; end;
        case 4
            if options.message, error 'Color image cannot have int8, int16 or int32 format.'; end;
        case 5
            if options.message, error 'Unsupported Matlab data type. (char, logical, cell, struct, function_handle, class)'; end;
        case 6
            if options.message, error 'File already exists.'; end;
        case 7
            if options.message, error(['Failed to open the file ''' path '''.']); end;
        otherwise
            if exist('fname', 'var') && exist('fext', 'var')
                delete([fname fext]);
            end
            if exist('path_parent', 'var'), cd(path_parent); end
            rethrow(exception);
    end
    if exist('path_parent', 'var'), cd(path_parent); end
end
res = errcode;
end
