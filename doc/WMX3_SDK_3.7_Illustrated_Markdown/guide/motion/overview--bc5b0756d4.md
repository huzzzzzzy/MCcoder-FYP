# Overview

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Synchronization > Overview
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__s_y_n__b_a_s_i_c.html

## Overview

In synchronization control, a master axis and a slave axis are specified. When synchronization control is started, the current command position of the slave axis is synchronized to the current command position of the master axis. Any
subsequent changes to the master axis command position also changes the slave axis command position by an equal amount.

Any number of slave axes can have the same master axis. A master axis cannot be the slave axis of a different master axis. A slave axis cannot be commanded by motion commands.

When the function to start sync control returns (with no error), sync control has been already established. The master axis can be immediately moved, and the slave axis will follow.

Sync control can be started with the following function.

SetSyncMasterSlave

Sync control can be stopped with the following function.

ResolveSync

A sync phase offset or a sync gear ratio can be applied to a sync slave axis with the following functions.

SetAbsoluteSyncPhase AddRelativeSyncPhase SetSyncGearRatio

Sync can be resolved while the master and slave axes are in motion using the following function.

SyncToJog

Combine sync, which commands a slave axis with two master axes, can be started with the following function.

SetSyncCombine

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
