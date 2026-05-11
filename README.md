# MicroGridInspector

OpenCV kullanılarak geliştirilen, mikroskop görüntülerinden mozaik oluşturma ve referanslı/referanssız hata tespit sistemi.

## Proje Özeti

Bu proje, mikroskop altında görüntülenen yüzeylerin otomatik olarak incelenmesi amacıyla geliştirilmiştir.

Sistem aşağıdaki temel işlemleri gerçekleştirmektedir:

- Grid tabanlı mikroskop görüntülerinin alınması
- Çok sayıda görüntünün birleştirilerek büyük bir mozaik görüntü oluşturulması
- Kusur ve anomalilerin tespit edilmesi
- Referans görüntü kullanarak veya referans görüntü olmadan inceleme yapılması

Sistem, snake scan (yılan tarama) mantığıyla elde edilen çoklu mikroskop görüntülerini birleştirerek daha geniş bir inceleme alanı oluşturur.

## Özellikler

- Grid tabanlı görüntü toplama
- Snake scan hareket mantığı
- Otomatik mozaik oluşturma (stitching)
- OpenCV tabanlı görüntü işleme
- Referanslı ve referanssız hata tespiti
- OCR ile hücre konumlandırma denemeleri
- Manuel ve deneysel stitching yöntemleri
- 
## English Summary

Microscope-based mosaic generation and reference-free defect detection system using OpenCV.

## Project Overview

This project was developed to inspect microscopic surfaces by:

- Capturing grid-based microscope images
- Generating large mosaic images
- Detecting defects and anomalies
- Performing reference-free inspection using OpenCV

The system uses snake-scan image acquisition and image stitching techniques to create a larger inspection area from multiple microscope captures.

## Features

- Grid-based image acquisition
- Snake scan movement logic
- Automatic mosaic generation
- OpenCV-based image processing
- Reference-free defect detection
- OCR experiments for tile localization
- Manual and experimental stitching methods


## Technologies Used

- Python
- OpenCV
- NumPy
- Pytesseract OCR
