clc
close all
clear

fid = fopen('cea/design_point.csv');
C = textscan(fid, '%s %f %s', 'Delimiter', ',', 'HeaderLines', 1);
fclose(fid);

names = C{1};
vals  = C{2};
cea_val = @(name) vals(strcmp(names, name));

% ---- CEA design point values (from cea/design_point.csv) ----
Oxidiser_Fuel_Ratio        = cea_val('Oxidiser to fuel ratio');
Chamber_Pressure           = cea_val('Chamber Pressure') * 1e5;      % Pa
Expansion_Ratio            = cea_val('Expansion Ratio');             % Ae/At
Characteristic_Velocity    = cea_val('Characteristic Velocity');     % m/s
Sea_Level_Specific_Impulse = cea_val('Sea Level Specific Impulse');  % s
Chamber_Gamma              = cea_val('Chamber Gamma');

Sea_Level_Thrust_Required  = 2000;      % N
eta_cstar                  = 0.95;      % c* efficiency
gravity                    = 9.80665;   % m/s^2
Sea_Level_Pressure         = 101325;    % Pa

% Calculations

Thrust_Coefficient = Sea_Level_Specific_Impulse * gravity / Characteristic_Velocity;
Real_Characteristic_Velocity = eta_cstar * Characteristic_Velocity;
Real_Specific_Impulse = Real_Characteristic_Velocity * Thrust_Coefficient / gravity;

Total_Mass_Flow_Rate = Sea_Level_Thrust_Required / (Real_Specific_Impulse * gravity);
Fuel_Mass_Flow = Total_Mass_Flow_Rate / (1 + Oxidiser_Fuel_Ratio);
Oxidiser_Mass_Flow = Total_Mass_Flow_Rate * Oxidiser_Fuel_Ratio / (1 + Oxidiser_Fuel_Ratio);

Throat_Area = Sea_Level_Thrust_Required / (Thrust_Coefficient * Chamber_Pressure);
Throat_Area_Check = Total_Mass_Flow_Rate * Real_Characteristic_Velocity / Chamber_Pressure;
Throat_Diameter = sqrt((4 * Throat_Area / pi));
Exit_Area = Expansion_Ratio * Throat_Area;
Exit_Diameter = sqrt((4 * Exit_Area / pi));

% Results
fprintf('\n=== Engine sizing at %.0f N sea-level thrust ===\n', Sea_Level_Thrust_Required);
fprintf('c* efficiency assumed    %8.2f\n', eta_cstar);
fprintf('\n-- Performance --\n');
fprintf('Thrust coefficient CF    %8.4f\n', Thrust_Coefficient);
fprintf('Ideal c*                 %8.1f m/s\n', Characteristic_Velocity);
fprintf('Real c*                  %8.1f m/s\n', Real_Characteristic_Velocity);
fprintf('Ideal Isp (sea level)    %8.2f s\n', Sea_Level_Specific_Impulse);
fprintf('Real Isp (sea level)     %8.2f s\n', Real_Specific_Impulse);
fprintf('\n-- Mass flow --\n');
fprintf('Total                    %8.4f kg/s\n', Total_Mass_Flow_Rate);
fprintf('Fuel (EtOH75)            %8.4f kg/s\n', Fuel_Mass_Flow);
fprintf('Oxidiser (LOX)           %8.4f kg/s\n', Oxidiser_Mass_Flow);
fprintf('\n-- Geometry --\n');
fprintf('Throat area              %8.3f cm^2\n', Throat_Area*1e4);
fprintf('Throat area (check)      %8.3f cm^2\n', Throat_Area_Check*1e4);
fprintf('Throat diameter          %8.2f mm\n', Throat_Diameter*1000);
fprintf('Expansion ratio          %8.3f\n', Expansion_Ratio);
fprintf('Exit area                %8.3f cm^2\n', Exit_Area*1e4);
fprintf('Exit diameter            %8.2f mm\n', Exit_Diameter*1000);
