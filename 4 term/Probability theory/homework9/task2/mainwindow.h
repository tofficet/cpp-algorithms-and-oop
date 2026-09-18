#ifndef MAINWINDOW_H
#define MAINWINDOW_H

#include <QMainWindow>
#include <QTimer>
#include <QPushButton>
#include <QLabel>
#include <QLineEdit>
#include <QTextEdit>
#include <QPainter>
#include <chrono>
#include <vector>
#include "discrete_random_variable.h"

using namespace std;

class MainWindow : public QMainWindow
{
    Q_OBJECT

public:
    MainWindow(QWidget *parent = nullptr);
    ~MainWindow();

private slots:
    void onLoadDistribution();
    void onStart();
    void onStop();
    void onReset();
    void onAnimationTick();
    void showResult();

private:
    void setupUI();
    void updatePositionDisplay();
    void calculateResultDistribution();
    void startNextStep();
    
    class WalkWidget : public QWidget {
    public:
        WalkWidget(QWidget* parent = nullptr);
        void setPosition(double pos);
        void setMinMax(double minVal, double maxVal);
        double getMinVal() const { return m_minVal; }
        double getMaxVal() const { return m_maxVal; }
        
    protected:
        void paintEvent(QPaintEvent* event) override;
        
    private:
        double m_position;
        double m_minVal;
        double m_maxVal;
    };
    
    double m_startPosition;
    int m_totalSteps;
    DiscreteRandomVariable m_stepDistribution;
    DiscreteRandomVariable m_resultDistribution;
    
    double m_currentPosition;
    int m_currentStep;
    vector<double> m_stepValues;
    double m_currentStepStartPos;
    double m_currentStepEndPos;
    double m_currentStepProgress;
    chrono::time_point<chrono::steady_clock> m_stepStartTime;
    bool m_isWalking;
    
    QTimer* m_animationTimer;
    
    QLineEdit* m_startPosEdit;
    QLineEdit* m_stepsEdit;
    QLabel* m_stepDistLabel;
    QLabel* m_statusLabel;
    QPushButton* m_loadBtn;
    QPushButton* m_startBtn;
    QPushButton* m_stopBtn;
    QPushButton* m_resetBtn;
    QPushButton* m_resultBtn;
    QLabel* m_positionLabel;
    QLabel* m_stepLabel;
    QTextEdit* m_resultText;
    WalkWidget* m_walkWidget;
};

#endif // MAINWINDOW_H